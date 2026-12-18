// Compiles the design files (.dc.html) into React components.
// usage: node tools/dc2react.mjs <in.dc.html> <out.jsx> <ComponentName> [Child=./Child ...]
import fs from 'node:fs';
import { parse } from 'parse5';

const [, , inFile, outFile, compName, ...childArgs] = process.argv;
if (!inFile || !outFile || !compName) {
  console.error('usage: dc2react <in.dc.html> <out.jsx> <ComponentName> [Child=./Child ...]');
  process.exit(1);
}
const children = {};
childArgs.forEach((a) => { const [n, p] = a.split('='); children[n] = p; });

const html = fs.readFileSync(inFile, 'utf8');
const doc = parse(html);

function find(node, pred) {
  if (pred(node)) return node;
  for (const c of node.childNodes || []) { const r = find(c, pred); if (r) return r; }
  if (node.content) return find(node.content, pred);
  return null;
}
const xdc = find(doc, (n) => n.tagName === 'x-dc');
const scriptEl = find(doc, (n) => n.tagName === 'script' && (n.attrs || []).some((a) => a.name === 'type' && a.value === 'text/x-dc'));
if (!xdc || !scriptEl) throw new Error('not a design file: ' + inFile);
const script = (scriptEl.childNodes || []).map((c) => c.value || '').join('');

let css = '';
const EVENTS = {};
['click', 'change', 'submit', 'input', 'keydown', 'keyup', 'keypress', 'focus', 'blur', 'scroll', 'wheel',
  'mouseenter', 'mouseleave', 'mousemove', 'mousedown', 'mouseup', 'mouseover', 'mouseout',
  'pointerdown', 'pointerup', 'pointermove', 'pointerenter', 'pointerleave', 'pointercancel',
  'touchstart', 'touchend', 'touchmove', 'dblclick', 'contextmenu', 'load', 'error', 'animationend', 'transitionend']
  .forEach((e) => {
    const special = { dblclick: 'DoubleClick', contextmenu: 'ContextMenu', keydown: 'KeyDown', keyup: 'KeyUp', keypress: 'KeyPress', animationend: 'AnimationEnd', transitionend: 'TransitionEnd' };
    let name = special[e];
    if (!name) {
      name = e.replace(/^(mouse|pointer|touch)(.*)$/, (m, a, b) => a[0].toUpperCase() + a.slice(1) + b[0].toUpperCase() + b.slice(1));
      if (name === e) name = e[0].toUpperCase() + e.slice(1);
    }
    EVENTS['on' + e] = 'on' + name;
  });
const RENAME = {
  class: 'className', for: 'htmlFor', tabindex: 'tabIndex', readonly: 'readOnly', maxlength: 'maxLength', minlength: 'minLength',
  autocomplete: 'autoComplete', autofocus: 'autoFocus', spellcheck: 'spellCheck', contenteditable: 'contentEditable',
  crossorigin: 'crossOrigin', colspan: 'colSpan', rowspan: 'rowSpan', inputmode: 'inputMode', enterkeyhint: 'enterKeyHint',
  novalidate: 'noValidate', srcset: 'srcSet', datetime: 'dateTime', 'http-equiv': 'httpEquiv', charset: 'charSet',
  playsinline: 'playsInline', autoplay: 'autoPlay', 'xlink:href': 'xlinkHref', 'xml:space': 'xmlSpace', 'xmlns:xlink': 'xmlnsXlink',
  'accept-charset': 'acceptCharset', referrerpolicy: 'referrerPolicy', fetchpriority: 'fetchPriority', allowfullscreen: 'allowFullScreen'
};
const BOOL = new Set(['disabled', 'required', 'checked', 'selected', 'multiple', 'hidden', 'open', 'autofocus', 'novalidate', 'readonly', 'defer', 'async', 'playsinline', 'muted', 'loop', 'controls', 'autoplay']);
const camel = (s) => s.replace(/-([a-z])/g, (m, c) => c.toUpperCase());
const HOLE = /\{\{\s*([^}]*?)\s*\}\}/g;

function holeExpr(path, scope) {
  const p = path.trim();
  if (p === 'true' || p === 'false' || p === 'null' || p === 'undefined') return p;
  if (/^-?\d+(\.\d+)?$/.test(p)) return p;
  if (/^'.*'$|^".*"$/.test(p)) return JSON.stringify(p.slice(1, -1));
  const parts = p.split('.');
  let head;
  if (parts[0] === '$index') head = scope.index || '0';
  else if (scope.vars[parts[0]]) head = scope.vars[parts[0]];
  else head = 'v' + acc(parts[0]);
  return head + parts.slice(1).map(acc).join('');
}
function acc(part) {
  return /^[A-Za-z_$][\w$]*$/.test(part) ? '?.' + part : '?.[' + JSON.stringify(part) + ']';
}
function isWholeHole(val) {
  const m = val.match(/^\s*\{\{\s*([^}]*?)\s*\}\}\s*$/);
  return m ? m[1] : null;
}
function interp(val, scope) {
  // template literal for mixed text and holes
  let out = '`', last = 0;
  val.replace(HOLE, (m, path, idx) => {
    out += val.slice(last, idx).replace(/[`\\]/g, '\\$&').replace(/\$\{/g, '\\${');
    out += '${s(' + holeExpr(path, scope) + ')}';
    last = idx + m.length;
    return m;
  });
  out += val.slice(last).replace(/[`\\]/g, '\\$&').replace(/\$\{/g, '\\${') + '`';
  return out;
}
function valueExpr(val, scope) {
  const whole = isWholeHole(val);
  if (whole !== null) return holeExpr(whole, scope);
  if (HOLE.test(val)) { HOLE.lastIndex = 0; return interp(val, scope); }
  HOLE.lastIndex = 0;
  return JSON.stringify(val);
}
function splitDecls(str) {
  const out = []; let depth = 0, cur = '', q = null, braces = 0;
  for (let i = 0; i < str.length; i++) {
    const ch = str[i];
    if (str.startsWith('{{', i)) braces++;
    if (str.startsWith('}}', i) && braces) braces--;
    if (q) { if (ch === q) q = null; cur += ch; continue; }
    if (ch === '"' || ch === "'") { q = ch; cur += ch; continue; }
    if (ch === '(') depth++;
    if (ch === ')') depth--;
    if (ch === ';' && depth === 0 && braces === 0) { out.push(cur); cur = ''; continue; }
    cur += ch;
  }
  if (cur.trim()) out.push(cur);
  return out;
}
function styleExpr(val, scope) {
  const decls = splitDecls(val).map((d) => d.trim()).filter(Boolean);
  const props = [];
  for (const d of decls) {
    const i = d.indexOf(':');
    if (i < 0 || HOLE.test(d.slice(0, i))) { HOLE.lastIndex = 0; return 'css(' + valueExpr(val, scope) + ')'; }
    HOLE.lastIndex = 0;
    const name = d.slice(0, i).trim();
    const v = d.slice(i + 1).trim();
    let key;
    if (name.startsWith('--')) key = name;
    else if (name.startsWith('-')) key = camel(name.slice(1)).replace(/^./, (c) => c.toUpperCase());
    else key = camel(name);
    props.push(JSON.stringify(key) + ': ' + valueExpr(v, scope));
  }
  return '{ ' + props.join(', ') + ' }';
}

const NO_WS = new Set(['svg', 'g', 'defs', 'ul', 'ol', 'table', 'thead', 'tbody', 'tr', 'select', 'linearGradient', 'radialGradient', 'clipPath', 'mask', 'filter', 'pattern', 'marker', 'symbol']);

function genChildren(node, scope, parentTag) {
  return (node.childNodes || []).map((c) => gen(c, scope, parentTag)).filter((x) => x !== '').join('');
}

let loopDepth = 0;
function gen(node, scope, parentTag) {
  if (node.nodeName === '#comment') return '';
  if (node.nodeName === '#text') {
    const txt = node.value;
    if (!txt.trim()) {
      if (NO_WS.has(parentTag) || node.parentNode && node.parentNode.namespaceURI === 'http://www.w3.org/2000/svg') return '';
      return '{" "}';
    }
    let out = '', last = 0;
    txt.replace(HOLE, (m, path, idx) => {
      if (idx > last) out += '{' + JSON.stringify(txt.slice(last, idx)) + '}';
      out += '{t(' + holeExpr(path, scope) + ')}';
      last = idx + m.length;
      return m;
    });
    if (last < txt.length) out += '{' + JSON.stringify(txt.slice(last)) + '}';
    return out;
  }
  const tag = node.tagName;
  if (!tag) return genChildren(node, scope, parentTag);
  const attrs = {};
  (node.attrs || []).forEach((a) => { attrs[a.prefix ? a.prefix + ':' + a.name : a.name] = a.value; });

  if (tag === 'helmet') {
    for (const c of node.childNodes || []) {
      if (c.tagName === 'style') css += (c.childNodes || []).map((x) => x.value || '').join('') + '\n';
    }
    return '';
  }
  if (tag === 'script' || tag === 'template') return '';
  if (tag === 'x-dc') return genChildren(node, scope, tag);
  if (tag === 'sc-if') {
    const cond = valueExpr(attrs.value || 'false', scope);
    return '{(' + cond + ') ? (<>' + genChildren(node, scope, parentTag) + '</>) : null}';
  }
  if (tag === 'sc-for') {
    const as = attrs.as || 'item';
    loopDepth++;
    const vn = '$_' + as.replace(/[^\w$]/g, '_') + loopDepth;
    const ix = '$i' + loopDepth;
    const inner = { vars: Object.assign({}, scope.vars, { [as]: vn }), index: ix };
    const body = genChildren(node, inner, parentTag);
    loopDepth--;
    return '{list(' + valueExpr(attrs.list || '[]', scope) + ').map((' + vn + ', ' + ix + ') => (<React.Fragment key={' + ix + '}>' + body + '</React.Fragment>))}';
  }
  if (tag === 'dc-import') {
    const name = attrs.name;
    if (!children[name]) throw new Error('missing child component mapping for ' + name);
    const props = Object.entries(attrs).filter(([k]) => k !== 'name' && !k.startsWith('hint-'))
      .map(([k, val]) => camel(k) + '={' + valueExpr(val, scope) + '}');
    return '<' + name + ' ' + props.join(' ') + ' />';
  }
  if (tag === 'style') {
    const text = (node.childNodes || []).map((x) => x.value || '').join('');
    return '<style dangerouslySetInnerHTML={{ __html: ' + JSON.stringify(text) + ' }} />';
  }

  const props = [];
  const isField = tag === 'input' || tag === 'textarea' || tag === 'select';
  for (const [k, val] of Object.entries(attrs)) {
    if (k.startsWith('hint-')) continue;
    if (k === 'style') { props.push('style={' + styleExpr(val, scope) + '}'); continue; }
    if (k === 'ref') { props.push('ref={' + valueExpr(val, scope) + '}'); continue; }
    if (EVENTS[k]) { props.push(EVENTS[k] + '={' + valueExpr(val, scope) + '}'); continue; }
    if (/^on[a-z]+$/.test(k)) throw new Error('unknown event ' + k);
    let name;
    if (k.startsWith('aria-') || k.startsWith('data-')) name = k;
    else if (RENAME[k]) name = RENAME[k];
    else if (k.includes('-')) name = camel(k);
    else name = k;
    const hole = isWholeHole(val);
    if (isField && (k === 'value' || k === 'checked')) {
      if (hole === null) name = k === 'value' ? 'defaultValue' : 'defaultChecked';
    }
    if (BOOL.has(k) && hole === null) { props.push(name + '={true}'); continue; }
    props.push(name + '={' + valueExpr(val, scope) + '}');
  }
  const inner = genChildren(node, scope, tag);
  const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
  if (VOID.has(tag) || !inner) return '<' + tag + (props.length ? ' ' + props.join(' ') : '') + ' />';
  if (tag === 'textarea') return '<' + tag + (props.length ? ' ' + props.join(' ') : '') + ' />';
  return '<' + tag + (props.length ? ' ' + props.join(' ') : '') + '>' + inner + '</' + tag + '>';
}

const jsx = genChildren(xdc, { vars: {}, index: null }, 'x-dc');
const imports = Object.entries(children).map(([n, p]) => `import ${n} from '${p}';`).join('\n');
const out = `'use client';
// Generated by tools/dc2react.mjs from ${inFile.split('/').pop()}. Edit the design source and recompile.
/* eslint-disable */
import React from 'react';
import { DCLogic, useDC, t, s, list, css } from '@/lib/dc';
${imports}

const CSS = ${JSON.stringify(css)};

${script.trim()}

export default function ${compName}(props) {
  const v = useDC(Component, props);
  return (<>{CSS ? <style dangerouslySetInnerHTML={{ __html: CSS }} /> : null}${jsx}</>);
}
`;
fs.writeFileSync(outFile, out);
console.log('wrote', outFile, out.length);

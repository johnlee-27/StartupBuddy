'use client';
// A small runtime for components compiled from the design files
// (tools/dc2react.mjs). Each compiled component keeps its original logic
// class: renderVals() returns the values its markup reads, and the class
// has React-style props, state, setState and lifecycle methods.
import { useEffect, useReducer, useRef } from 'react';

export class DCLogic {
  constructor() {
    this.props = {};
    this.state = undefined;
    this._rerender = null;
  }
  setState(partial, cb) {
    const prev = this.state || {};
    const next = typeof partial === 'function' ? partial(prev, this.props) : partial;
    if (next == null) return;
    this.state = Object.assign({}, prev, next);
    if (this._rerender) this._rerender();
    if (cb) setTimeout(cb, 0);
  }
  forceUpdate() {
    if (this._rerender) this._rerender();
  }
  renderVals() {
    return {};
  }
}

export function useDC(Logic, props) {
  const ref = useRef(null);
  const [, bump] = useReducer((x) => x + 1, 0);
  if (!ref.current) {
    const inst = new Logic();
    inst.props = props;
    if (typeof inst.getInitialState === 'function') inst.state = inst.getInitialState();
    ref.current = { inst, prevProps: props, prevState: inst.state, mounted: false };
  }
  const box = ref.current;
  const inst = box.inst;
  inst.props = props;
  inst._rerender = bump;
  const vals = inst.renderVals() || {};

  useEffect(() => {
    box.mounted = true;
    if (inst.componentDidMount) inst.componentDidMount();
    return () => {
      box.mounted = false;
      inst._rerender = null;
      if (inst.componentWillUnmount) inst.componentWillUnmount();
    };
  }, []);

  useEffect(() => {
    if (!box.mounted) return;
    if (inst.componentDidUpdate && (box.prevProps !== props || box.prevState !== inst.state)) {
      inst.componentDidUpdate(box.prevProps, box.prevState || {});
    }
    box.prevProps = props;
    box.prevState = inst.state;
  });

  return vals;
}

// Text in markup: nothing for empty values, numbers and strings as they are.
export function t(v) {
  if (v == null || v === false || v === true) return '';
  if (typeof v === 'object') return '';
  return v;
}

export function s(v) {
  return v == null ? '' : String(v);
}

export function list(v) {
  return Array.isArray(v) ? v : [];
}

// A style string built at runtime, as a React style object.
export function css(str) {
  const out = {};
  String(str || '').split(';').forEach((d) => {
    const i = d.indexOf(':');
    if (i < 0) return;
    const name = d.slice(0, i).trim();
    if (!name) return;
    const key = name.startsWith('--') ? name : name.replace(/^-/, '').replace(/-([a-z])/g, (m, c) => c.toUpperCase()).replace(/^(webkit|moz|ms)/, (m) => m[0].toUpperCase() + m.slice(1));
    out[key] = d.slice(i + 1).trim();
  });
  return out;
}

// Rebuilds every design: runs the Python generators, then compiles each .dc.html into a React component.
import { execFileSync } from 'node:child_process';
const run = (cmd, args, cwd) => execFileSync(cmd, args, { stdio: 'inherit', cwd });
run('python3', ['app_founder.py'], 'design');
run('python3', ['app_investor.py'], 'design');
run('python3', ['app_ecell.py'], 'design');
run('python3', ['landing_patch.py'], 'design');
const c = (src, out, name, ...imports) => run('node', ['tools/dc2react.mjs', src, out, name, ...imports]);
c('design/out/Founder.dc.html', 'components/compiled/FounderApp.jsx', 'FounderApp');
c('design/out/Investor.dc.html', 'components/compiled/InvestorApp.jsx', 'InvestorApp');
c('design/out/Hub.dc.html', 'components/compiled/HubApp.jsx', 'HubApp');
c('design/landing/Stage.dc.html', 'components/compiled/Stage.jsx', 'Stage');
c('design/landing/Main.dc.html', 'components/compiled/Landing.jsx', 'Landing', 'Stage=./Stage');

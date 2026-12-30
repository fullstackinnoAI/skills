/* Fullstackinno. One deterministic planner for the CLI and the offline explorer.
 * It plans handoffs. It does not run an AI model or any external tools. */
function plan(catalog, task, selected, direct = false) {
  const skill = id => catalog.skills.find(s => s.idx === id || s.id === id);
  const flow = catalog.flows.find(f => f.key === task);
  const owner = skill(flow ? flow.owner : task);
  if (!owner) throw new Error('Unknown task: ' + task);
  const candidates = flow ? flow.calls : owner.options.map(n => [n, skill(n).trigger]);
  const needs = new Set((selected ?? flow?.on ?? []).map(x => skill(x)?.idx));
  if ([...needs].some(n => !candidates.some(c => c[0] === n))) throw new Error('Invalid subtask');
  if (owner.idx === 21 && [22,23,24,25,26].filter(x=>needs.has(x)).length > 1)
    throw new Error('请选择一个主实验');
  const steps = [], seen = new Set(), skipped = [];
  function add(n, why, via) {
    if(seen.has(n)) return;
    const s = skill(n);
    steps.push({idx:n, id:s.id, why, via, result:s.result});
    seen.add(n);
  }
  const section = catalog.routers[owner.sec];
  if (!direct) {
    add(1, '读取任务目标和现有证据，选定唯一主责', '总控');
    if (owner.sec) add(section, catalog.blocks[owner.sec]+'负责此次任务', '板块');
  }
  add(owner.idx, owner.trigger, '主责');
  for (const [n, why] of candidates) {
    if (!needs.has(n)) {
      skipped.push({idx:n,id:skill(n).id,why:'未选择本项需求，已有成果可直接沿用'});
      continue;
    }
    // Only expand explicitly selected work; never recursively expand dependencies.
    const child = skill(n);
    add(n, why, child.sec === owner.sec ? '按需调用' : child.sec ? '跨板块委托' : '公共能力');
  }
  return {task,owner:owner.id,steps,skipped,deliver:owner.result,stop:flow?.stop ?? '本次交付完成后返回，不递归展开后续任务。'};
}
if (typeof module !== 'undefined' && module.exports) {
  module.exports = plan;
  if (require.main === module) {
    const args = process.argv.slice(2), catalog = require('../catalog.json');
    const request = args.filter(a => !a.startsWith('--'));
    const picks = request.slice(1).map(k => /^\d+$/.test(k) ? Number(k) : k);
    const chosen = args.includes('--none') ? [] : picks.length ? picks : undefined;
    console.log(JSON.stringify(plan(catalog,request[0] || 'hardware',chosen,args.includes('--direct')),null,2));
  }
}

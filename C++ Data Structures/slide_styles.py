"""CSS styles for deep lecture presentation."""
STYLES = """
    :root {
      --stanford-cardinal: #8C1515;
      --stanford-dark: #2E2D29;
      --mit-red: #A31F34;
      --mit-gray: #8A8B8C;
      --cisco-blue: #049FD9;
      --navy: #003262;
      --gold: #BFA181;
      --code-bg: #1e1e2e;
      --hl-bg: #fff5f5;
      --hl-border: #8C1515;
    }
    .reveal { font-family: 'IBM Plex Sans Arabic','Source Serif 4',Georgia,serif; color: var(--stanford-dark); }
    .reveal .slides, .reveal .slides section { text-align: right; }
    .reveal h1,.reveal h2,.reveal h3 {
      font-family: 'IBM Plex Sans Arabic','Source Serif 4',Georgia,serif;
      font-weight: 700; color: var(--navy); text-transform: none; letter-spacing: 0;
    }
    .reveal h1 { font-size: 2em; border-bottom: 4px solid var(--stanford-cardinal); padding-bottom: .3em; display: inline-block; }
    .reveal h2 { font-size: 1.45em; border-right: 5px solid var(--stanford-cardinal); padding-right: .5em; margin-bottom: .6em; }
    .reveal h3 { font-size: 1.05em; color: var(--mit-red); }
    .reveal .subtitle { font-size: .5em; color: var(--mit-gray); font-weight: 400; margin-top: .5em; }
    .reveal pre { direction: ltr; text-align: left; font-family: 'JetBrains Mono',monospace; font-size: .48em;
      box-shadow: 0 4px 20px rgba(0,0,0,.15); border-radius: 8px; width: 100%; margin: .4em 0; }
    .reveal pre code { max-height: 420px; padding: 1em !important; background: var(--code-bg) !important;
      color: #cdd6f4; border-radius: 8px; line-height: 1.45; }
    .reveal code { font-family: 'JetBrains Mono',monospace; color: var(--stanford-cardinal); background: #f0f0f0; padding: .1em .3em; border-radius: 3px; }
    .reveal pre code { color: #cdd6f4; background: var(--code-bg) !important; }
    .reveal table { font-size: .58em; margin: .5em auto; border-collapse: collapse; width: 95%; }
    .reveal table th { background: var(--navy); color: #fff; padding: .5em .8em; font-weight: 600; }
    .reveal table td { padding: .4em .7em; border-bottom: 1px solid #e0e0e0; }
    .reveal table tr:nth-child(even) { background: #f5f5f5; }
    .reveal ul,.reveal ol { font-size: .78em; line-height: 1.7; }
    .reveal li { margin-bottom: .25em; }
    .reveal .highlight-box { background: linear-gradient(135deg,#fff5f5,#fff); border-right: 4px solid var(--stanford-cardinal);
      padding: .7em 1em; margin: .5em 0; border-radius: 0 8px 8px 0; font-size: .75em; }
    .reveal .info-box { background: linear-gradient(135deg,#f0f7ff,#fff); border-right: 4px solid var(--cisco-blue);
      padding: .7em 1em; margin: .5em 0; border-radius: 0 8px 8px 0; font-size: .75em; }
    .reveal .warn-box { background: linear-gradient(135deg,#fff8e6,#fff); border-right: 4px solid #f39c12;
      padding: .7em 1em; margin: .5em 0; border-radius: 0 8px 8px 0; font-size: .75em; }
    .reveal .two-columns { display: grid; grid-template-columns: 1fr 1fr; gap: 1.2em; align-items: start; }
    .reveal .three-columns { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: .8em; }
    .reveal .complexity { font-family: 'JetBrains Mono',monospace; color: var(--navy); font-weight: 500; }
    .reveal .footer-bar { position: fixed; bottom: 0; left: 0; right: 0; height: 4px;
      background: linear-gradient(90deg,var(--stanford-cardinal),var(--navy),var(--cisco-blue)); }
    .title-slide { text-align: center !important; }
    .title-slide h1 { border: none; font-size: 2.2em; color: var(--navy); }
    .title-slide .course-code { font-family: 'JetBrains Mono',monospace; color: var(--stanford-cardinal);
      font-size: .48em; letter-spacing: .15em; margin-bottom: .5em; }
    .title-slide .instructor { font-size: .48em; color: var(--mit-gray); margin-top: 1.2em; }
    .title-slide .badge-row { display: flex; justify-content: center; gap: 1.5em; margin-top: 1.5em; font-size: .4em; color: var(--mit-gray); }
    .title-slide .badge-row span { padding: .3em .8em; border: 1px solid #ddd; border-radius: 2px; }
    .section-slide { background: linear-gradient(135deg,var(--navy),#1a3a5c) !important; color: #fff !important; text-align: center !important; }
    .section-slide h2 { color: #fff !important; border: none !important; font-size: 1.8em; }
    .section-slide p { color: var(--gold); font-size: .65em; }
    .memory-grid { display: flex; gap: 0; justify-content: center; direction: ltr; font-family: 'JetBrains Mono',monospace;
      font-size: .5em; margin: .6em 0; flex-wrap: wrap; }
    .memory-grid.small .memory-cell { min-width: 42px; padding: .5em .6em; }
    .memory-cell { border: 2px solid var(--navy); padding: .6em .9em; text-align: center; min-width: 52px; background: #fff; }
    .memory-cell.hl { background: var(--hl-bg); border-color: var(--hl-border); box-shadow: 0 0 0 2px rgba(140,21,21,.3); }
    .memory-cell .index { font-size: .65em; color: var(--mit-gray); display: block; margin-bottom: .2em; }
    .memory-cell .value { font-size: 1.1em; font-weight: bold; color: var(--stanford-cardinal); }
    .memory-address { font-size: .45em; color: var(--cisco-blue); display: block; margin-top: .2em; }
    .diagram-label { font-size: .65em; color: var(--navy); font-weight: 600; margin: .3em 0; text-align: center; }
    .diagram-note { font-size: .6em; color: var(--mit-gray); text-align: center; margin-top: .4em; }
    .kw{color:#cba6f7}.type{color:#89b4fa}.num{color:#fab387}.str{color:#a6e3a1}.com{color:#6c7086;font-style:italic}.fn{color:#89dceb}
    .stack-diagram { display: grid; grid-template-columns: 1fr 1fr; gap: 1em; font-size: .55em; direction: rtl; }
    .mem-region { border: 2px solid #ddd; border-radius: 8px; padding: .8em; }
    .mem-region.heap { border-color: var(--cisco-blue); background: #f0f9ff; }
    .mem-region.stack { border-color: var(--stanford-cardinal); background: #fff5f5; }
    .region-title { font-weight: 700; color: var(--navy); display: block; margin-bottom: .3em; }
    .region-desc { font-size: .85em; color: var(--mit-gray); margin-bottom: .5em; }
    .stack-blocks,.heap-blocks { display: flex; flex-direction: column; gap: .3em; }
    .block { padding: .4em .6em; border-radius: 4px; text-align: center; font-family: 'JetBrains Mono',monospace; font-size: .9em; }
    .block.local { background: #ffe0e0; border: 1px solid var(--stanford-cardinal); }
    .block.dyn { background: #d0ebff; border: 1px solid var(--cisco-blue); }
    .stack-arrow { text-align: center; font-size: .8em; color: var(--stanford-cardinal); margin-top: .4em; }
    .bigo-chart { width: 100%; max-height: 260px; display: block; margin: .5em auto; }
    .tree-diagram { font-size: .6em; text-align: center; }
    .tree-root { background: var(--navy); color: #fff; padding: .5em 1.5em; border-radius: 6px; display: inline-block; font-weight: 700; }
    .tree-branches { display: flex; justify-content: center; gap: 2em; margin: 1em 0; }
    .tree-branches.second { margin-top: .5em; }
    .tree-node { padding: .4em 1em; border-radius: 4px; font-weight: 600; margin-bottom: .4em; }
    .tree-node.linear { background: #e8f4fd; border: 2px solid var(--cisco-blue); }
    .tree-node.nonlinear { background: #fde8e8; border: 2px solid var(--stanford-cardinal); }
    .tree-node.static { background: #f0f0f0; border: 2px solid #999; }
    .tree-node.dynamic { background: #e8fde8; border: 2px solid #2ecc71; }
    .tree-children { display: flex; gap: .4em; flex-wrap: wrap; justify-content: center; }
    .tree-children span { background: #fff; border: 1px solid #ccc; padding: .2em .5em; border-radius: 3px; font-family: 'JetBrains Mono',monospace; }
    .adt-diagram { text-align: center; font-size: .6em; }
    .adt-box { background: var(--navy); color: #fff; padding: .8em 1.5em; border-radius: 8px; display: inline-block; }
    .impl-arrow { font-size: 1.2em; color: var(--stanford-cardinal); margin: .5em 0; }
    .impl-layer { display: flex; justify-content: center; gap: 1em; }
    .impl-box { background: #f5f5f5; border: 2px solid var(--cisco-blue); padding: .6em 1em; border-radius: 6px; }
    .matrix-visual { display: grid; grid-template-columns: auto 1fr; gap: 1em; align-items: start; }
    .matrix-grid { direction: ltr; font-family: 'JetBrains Mono',monospace; font-size: .55em; }
    .m-row { display: flex; }
    .m-cell { width: 36px; height: 36px; display: flex; align-items: center; justify-content: center;
      border: 1px solid #ccc; background: #fff; }
    .m-cell.h { background: var(--navy); color: #fff; font-weight: 600; }
    .m-cell.hl { background: var(--hl-bg); border-color: var(--hl-border); font-weight: bold; }
    .formula { font-family: 'JetBrains Mono',monospace; font-size: .55em; color: var(--navy); text-align: center; margin-top: .4em; }
    .ptr-diagram { text-align: center; }
    .ptr-formula { font-family: 'JetBrains Mono',monospace; font-size: .55em; color: var(--navy); margin-bottom: .5em; }
    .ptr-formula code { display: block; margin: .2em 0; background: #f0f0f0; padding: .3em; }
    .flow-steps { display: flex; align-items: center; justify-content: center; gap: .3em; flex-wrap: wrap;
      direction: ltr; font-size: .5em; margin: .5em 0; }
    .flow-step { background: var(--navy); color: #fff; padding: .4em .7em; border-radius: 4px; }
    .flow-arrow { color: var(--stanford-cardinal); font-weight: bold; }
    .compare-visual { display: grid; grid-template-columns: 1fr 1fr; gap: 1em; font-size: .55em; }
    .compare-card { border: 2px solid #ddd; border-radius: 8px; padding: .6em; }
    .compare-card.good { border-color: #2ecc71; background: #f0fff4; }
    .compare-card.bad { border-color: var(--stanford-cardinal); background: #fff5f5; }
    .slide-caption { font-size: .6em; color: var(--mit-gray); font-style: italic; margin-top: .3em; }
    .analogy-box { background: #fffbe6; border: 2px dashed var(--gold); padding: .7em 1em; border-radius: 8px; font-size: .72em; margin: .5em 0; }
    .analogy-box strong { color: var(--navy); }
"""

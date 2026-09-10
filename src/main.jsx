import { useEffect, useMemo, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { marked } from 'marked'
import DOMPurify from 'dompurify'
import {
  ArrowDownAZ,
  ArrowUpRight,
  BookOpen,
  ChevronDown,
  ChevronRight,
  CircleDot,
  ExternalLink,
  GitBranch,
  GitFork,
  Menu,
  PanelLeftClose,
  PanelLeftOpen,
  Search,
  SlidersHorizontal,
  Sparkles,
  X,
} from 'lucide-react'
import './styles.css'

const BRANCHES = {
  nn: { label: '神经网络', short: 'NN', color: 'olive', description: '表示、优化与生成的通用主干' },
  llm: { label: '大语言模型', short: 'LLM', color: 'coral', description: '预训练、对齐与推理' },
  vlm: { label: '视觉语言模型', short: 'VLM', color: 'sky', description: '视觉表征与跨模态对齐' },
  vln: { label: '视觉语言导航', short: 'VLN', color: 'violet', description: '指令、空间记忆与导航动作' },
  vla: { label: '视觉语言动作', short: 'VLA', color: 'teal', description: '语义知识落到具身控制' },
  wm: { label: '世界模型', short: 'WM', color: 'gold', description: '预测、规划与交互式环境' },
  map: { label: '三维重建与地图', short: '3D', color: 'rose', description: '几何、辐射场与空间语义地图' },
}

const TYPE_LABELS = {
  milestone: '里程碑',
  major: '重要工作',
  improvement: '改进工作',
  benchmark: '基准 / 数据',
  system: '系统材料',
}

const TYPE_ORDER = ['milestone', 'major', 'improvement', 'benchmark', 'system']

marked.setOptions({ headerIds: false, mangle: false })

function getInitialWork(works) {
  const query = new URLSearchParams(window.location.search).get('work')
  return works.find((work) => work.id === query)?.id || works[works.length - 1]?.id
}

function App() {
  const [works, setWorks] = useState([])
  const [selectedId, setSelectedId] = useState(null)
  const [report, setReport] = useState('')
  const [query, setQuery] = useState('')
  const [activeBranches, setActiveBranches] = useState(() => new Set(Object.keys(BRANCHES)))
  const [activeTypes, setActiveTypes] = useState(() => new Set(TYPE_ORDER))
  const [sort, setSort] = useState('asc')
  const [catalogView, setCatalogView] = useState('timeline')
  const [overview, setOverview] = useState(false)
  const [filtersOpen, setFiltersOpen] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [mobileTreeOpen, setMobileTreeOpen] = useState(true)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/works.json`)
      .then((response) => {
        if (!response.ok) throw new Error('无法加载知识库目录')
        return response.json()
      })
      .then((payload) => {
        const sorted = [...payload.works].sort((a, b) => a.year - b.year || a.id.localeCompare(b.id))
        setWorks(sorted)
        setSelectedId(getInitialWork(sorted))
      })
      .catch((cause) => setError(cause.message))
      .finally(() => setLoading(false))
  }, [])

  const selected = works.find((work) => work.id === selectedId) || null

  useEffect(() => {
    if (!selected) return
    const controller = new AbortController()
    setReport('')
    fetch(`${import.meta.env.BASE_URL}${selected.report}`, { signal: controller.signal })
      .then((response) => {
        if (!response.ok) throw new Error('报告暂时不可用')
        return response.text()
      })
      .then(setReport)
      .catch((cause) => {
        if (cause.name !== 'AbortError') setReport(`## 报告加载失败\n\n${cause.message}`)
      })
    const url = new URL(window.location.href)
    url.searchParams.set('work', selected.id)
    window.history.replaceState({}, '', url)
    return () => controller.abort()
  }, [selected])

  const visibleWorks = useMemo(() => {
    const normalized = query.trim().toLowerCase()
    return works.filter((work) => {
      if (!activeBranches.has(work.branch) || !activeTypes.has(work.type)) return false
      if (!normalized) return true
      return [work.name, work.title, work.summary_zh, work.branch, String(work.year), TYPE_LABELS[work.type]]
        .join(' ')
        .toLowerCase()
        .includes(normalized)
    })
  }, [works, activeBranches, activeTypes, query])

  const years = useMemo(() => {
    const groups = new Map()
    visibleWorks.forEach((work) => {
      if (!groups.has(work.year)) groups.set(work.year, [])
      groups.get(work.year).push(work)
    })
    return [...groups.entries()].sort(([a], [b]) => (sort === 'asc' ? a - b : b - a))
  }, [visibleWorks, sort])

  const stats = useMemo(() => ({
    total: works.length,
    visible: visibleWorks.length,
    branches: new Set(visibleWorks.map((work) => work.branch)).size,
    reports: works.filter((work) => work.paper_status === 'verified').length,
  }), [works, visibleWorks])

  function chooseWork(id) {
    setSelectedId(id)
    setMobileTreeOpen(false)
  }

  function toggleSet(setter, value) {
    setter((current) => {
      const next = new Set(current)
      if (next.has(value)) next.delete(value)
      else next.add(value)
      return next
    })
  }

  function resetFilters() {
    setQuery('')
    setActiveBranches(new Set(Object.keys(BRANCHES)))
    setActiveTypes(new Set(TYPE_ORDER))
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand-lockup">
          <div className="brand-mark" aria-hidden="true"><Sparkles size={16} strokeWidth={2.4} /></div>
          <div>
            <div className="brand-name">RESEARCH ATLAS</div>
            <div className="brand-subtitle">神经网络研究发展地图</div>
          </div>
        </div>
        <div className="topbar-context">
          <span className="context-dot" />
          <span>KNOWLEDGE BASE</span>
          <span className="context-slash">/</span>
          <span>2026.07.21</span>
        </div>
        <button className="icon-button mobile-menu" onClick={() => setMobileTreeOpen((open) => !open)} aria-label="打开或关闭研究树">
          {mobileTreeOpen ? <X size={20} /> : <Menu size={20} />}
        </button>
      </header>

      <main className="workspace">
        <aside className={`tree-panel ${sidebarOpen ? '' : 'tree-panel-collapsed'} ${mobileTreeOpen ? 'mobile-open' : ''}`}>
          <div className="tree-heading">
            <div>
              <div className="panel-kicker">MAP / 01</div>
              <h1>发展脉络</h1>
            </div>
            <button className="icon-button desktop-collapse" onClick={() => setSidebarOpen((open) => !open)} aria-label={sidebarOpen ? '收起研究树' : '展开研究树'}>
              {sidebarOpen ? <PanelLeftClose size={18} /> : <PanelLeftOpen size={18} />}
            </button>
          </div>

          {!sidebarOpen ? (
            <div className="collapsed-rail" aria-label="研究树已收起">
              <GitBranch size={18} />
              <span>{stats.visible}</span>
            </div>
          ) : (
            <>
              <div className="tree-intro">从 1943 到今天，沿着架构、数据与具身交互的分叉，查看 147 项关键工作。</div>
              <div className="search-wrap">
                <Search size={16} aria-hidden="true" />
                <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="搜索工作、年份或分支" aria-label="搜索工作、年份或分支" />
                {query && <button className="clear-search" onClick={() => setQuery('')} aria-label="清除搜索"><X size={14} /></button>}
              </div>
              <div className="toolbar-row">
                <button className={`filter-trigger ${filtersOpen ? 'is-active' : ''}`} onClick={() => setFiltersOpen((open) => !open)}>
                  <SlidersHorizontal size={14} /> 筛选 <span>{activeBranches.size + activeTypes.size}/{Object.keys(BRANCHES).length + TYPE_ORDER.length}</span>
                </button>
                <button className="sort-trigger" onClick={() => setSort((value) => value === 'asc' ? 'desc' : 'asc')} title="切换时间顺序">
                  {sort === 'asc' ? <ArrowDownAZ size={14} /> : <ArrowUpRight size={14} />} {sort === 'asc' ? '早 → 晚' : '晚 → 早'}
                </button>
              </div>
              <div className="catalog-tabs" role="tablist" aria-label="目录视图">
                <button className={catalogView === 'timeline' ? 'is-active' : ''} onClick={() => setCatalogView('timeline')} role="tab" aria-selected={catalogView === 'timeline'}>时间线目录</button>
                <button className={catalogView === 'tree' ? 'is-active' : ''} onClick={() => setCatalogView('tree')} role="tab" aria-selected={catalogView === 'tree'}>树状目录</button>
                <button className={`overview-toggle ${overview ? 'is-active' : ''}`} onClick={() => setOverview((value) => !value)} role="switch" aria-checked={overview}><span className="toggle-track"><span /></span>概述</button>
              </div>
              {filtersOpen && <FilterPanel activeBranches={activeBranches} activeTypes={activeTypes} toggleBranch={(branch) => toggleSet(setActiveBranches, branch)} toggleType={(type) => toggleSet(setActiveTypes, type)} reset={resetFilters} />}
              <div className="legend" aria-label="研究分支图例">
                {Object.entries(BRANCHES).map(([key, branch]) => <button key={key} className={`legend-item ${activeBranches.has(key) ? '' : 'is-muted'}`} onClick={() => toggleSet(setActiveBranches, key)}><span className={`legend-swatch ${branch.color}`} />{branch.short}</button>)}
              </div>
              <div className="tree-summary"><span><strong>{stats.visible}</strong> 项显示</span><span><strong>{stats.branches}</strong> 条分支</span><span><strong>{stats.reports}</strong> 篇有来源</span></div>
              {catalogView === 'timeline' ? <Timeline years={years} selectedId={selectedId} chooseWork={chooseWork} overview={overview} /> : <BranchTree works={visibleWorks} selectedId={selectedId} chooseWork={chooseWork} sort={sort} overview={overview} />}
            </>
          )}
        </aside>

        <section className="report-panel" aria-live="polite">
          {loading && <LoadingState />}
          {!loading && error && <ErrorState message={error} />}
          {!loading && !error && selected && <ReportView work={selected} report={report} />}
          {!loading && !error && !selected && <EmptyState reset={resetFilters} />}
        </section>
      </main>
    </div>
  )
}

function FilterPanel({ activeBranches, activeTypes, toggleBranch, toggleType, reset }) {
  return <div className="filter-panel">
    <div className="filter-section"><div className="filter-title">研究分支</div><div className="filter-options">{Object.entries(BRANCHES).map(([key, branch]) => <button key={key} className={`filter-chip ${activeBranches.has(key) ? 'is-selected' : ''}`} onClick={() => toggleBranch(key)}><span className={`legend-swatch ${branch.color}`} />{branch.label}</button>)}</div></div>
    <div className="filter-section"><div className="filter-title">工作类型</div><div className="filter-options">{TYPE_ORDER.map((type) => <button key={type} className={`filter-chip ${activeTypes.has(type) ? 'is-selected' : ''}`} onClick={() => toggleType(type)}>{TYPE_LABELS[type]}</button>)}</div></div>
    <button className="reset-filter" onClick={reset}>重置所有筛选</button>
  </div>
}

function Timeline({ years, selectedId, chooseWork, overview }) {
  const currentRef = useRef(null)
  useEffect(() => {
    currentRef.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }, [selectedId])
  return <div className="timeline" role="tree" aria-label="按时间排列的研究工作">
    {years.length === 0 && <div className="timeline-empty">没有匹配的工作。<br />尝试减少筛选条件。</div>}
    {years.map(([year, yearWorks]) => <div className="year-group" key={year}>
      <div className="year-label"><span>{year}</span><span className="year-count">{yearWorks.length}</span></div>
      <div className="year-track">
        <div className="year-line" />
        {yearWorks.map((work) => <WorkNode key={work.id} work={work} selected={work.id === selectedId} chooseWork={chooseWork} nodeRef={work.id === selectedId ? currentRef : null} overview={overview} />)}
      </div>
    </div>)}
  </div>
}

function BranchTree({ works, selectedId, chooseWork, sort, overview }) {
  return <div className="branch-tree" role="tree" aria-label="按研究分支排列的树状目录">
    {Object.entries(BRANCHES).map(([key, branch]) => {
      const branchWorks = works.filter((work) => work.branch === key).sort((a, b) => sort === 'asc' ? a.year - b.year || a.id.localeCompare(b.id) : b.year - a.year || b.id.localeCompare(a.id))
      return <section className={`branch-column ${branch.color}`} key={key}>
        <div className="branch-column-head"><span className="legend-swatch" /> <strong>{branch.label}</strong><small>{branchWorks.length}</small></div>
        {branchWorks.length === 0 ? <div className="branch-empty">已筛除</div> : <div className="branch-column-track">{branchWorks.map((work) => <WorkNode key={work.id} work={work} selected={work.id === selectedId} chooseWork={chooseWork} overview={overview} treeMode /> )}</div>}
      </section>
    })}
  </div>
}

function WorkNode({ work, selected, chooseWork, nodeRef, overview, treeMode = false }) {
  const branch = BRANCHES[work.branch]
  return <button ref={nodeRef} className={`work-node ${treeMode ? 'tree-work-node' : ''} ${selected ? 'is-selected' : ''}`} onClick={() => chooseWork(work.id)} role="treeitem" aria-selected={selected}>
    <span className={`node-dot ${branch.color}`}><CircleDot size={10} /></span>
    <span className="node-copy"><span className="node-title">{work.name}</span><span className="node-meta"><span className={`branch-code ${branch.color}`}>{branch.short}</span><span>{TYPE_LABELS[work.type]}</span><span>{work.year}</span></span>{overview && <span className="node-overview">{work.summary_zh}</span>}</span>
    {selected && <ChevronRight className="node-arrow" size={15} />}
  </button>
}

function ReportView({ work, report }) {
  const branch = BRANCHES[work.branch]
  const html = report ? DOMPurify.sanitize(marked.parse(report)) : ''
  return <article className="report-content">
    <div className="report-topline"><span className={`branch-pill ${branch.color}`}><span className="legend-swatch" />{branch.label}</span><span className="report-status">{TYPE_LABELS[work.type]}</span></div>
    <div className="report-heading">
      <div className="report-year">{work.date_label}</div>
      <h2>{work.title}</h2>
      <p className="report-lede">{work.summary_zh}</p>
    </div>
    <div className="report-links">
      <a className="source-link primary-link" href={work.paper_url} target="_blank" rel="noreferrer"><BookOpen size={15} />阅读论文原文 <ExternalLink size={13} /></a>
      {work.code_url && <a className="source-link" href={work.code_url} target="_blank" rel="noreferrer"><GitFork size={15} />官方代码 <ExternalLink size={13} /></a>}
    </div>
    <div className="report-divider" />
    {!report ? <ReportSkeleton /> : <div className="markdown-body" dangerouslySetInnerHTML={{ __html: html }} />}
    <footer className="report-footer"><div><span>WORK ID</span><strong>{work.id}</strong></div><div><span>UPSTREAM</span><strong>{work.parent_ids?.length ? work.parent_ids.join(' · ') : '—'}</strong></div><div><span>EVIDENCE</span><strong>{work.paper_status === 'verified' ? '论文已核验' : '官方材料'}</strong></div></footer>
  </article>
}

function ReportSkeleton() { return <div className="report-skeleton" aria-label="报告加载中"><span /><span /><span /><span /><span /></div> }
function LoadingState() { return <div className="center-state"><div className="spinner" /><p>正在载入研究地图…</p></div> }
function ErrorState({ message }) { return <div className="center-state error-state"><X size={22} /><h2>知识库未能载入</h2><p>{message}</p><small>请确认开发服务器已通过 `npm run dev` 启动。</small></div> }
function EmptyState({ reset }) { return <div className="center-state"><Search size={26} /><h2>没有匹配的工作</h2><p>调整左侧搜索或筛选条件，继续探索研究脉络。</p><button className="reset-button" onClick={reset}>重置筛选</button></div> }

export default App

createRoot(document.getElementById('root')).render(<App />)

import { useEffect, useState } from "react";
import { Navigate, NavLink, Route, Routes, useLocation } from "react-router-dom";
import { SlidesIndex, DeckPage } from "./slides.jsx";
import { PlanPage } from "./plan.jsx";
import { PlanDetail } from "./plans.jsx";
import { AutonomyIndex, AutonomyDetail } from "./autonomy.jsx";
import { SearchPage, GroupPage, TopicPage, ItemPage, RulesPage, TasksPage, ChangesPage, ProjectsPage, ProjectDetail, GlossaryPage, TablesPage, AboutPage, NotFound } from "./pages.jsx";

const NAV = [
  ["/", "Search", true], ["/rov", "ROV"], ["/float", "Float"], ["/team", "Team"], ["/projects", "Projects"], ["/plan", "Plan the work"], ["/plans/b", "Plan B"],
  ["/tasks", "Tasks and points"], ["/autonomy", "Autonomy"], ["/rules", "Rules"], ["/changes", "What changed"], ["/slides", "Slides"], ["/glossary", "Glossary"], ["/tables", "Tables"], ["/about", "About"],
];

function ScrollTop() {
  const { pathname } = useLocation();
  useEffect(() => { window.scrollTo(0, 0); }, [pathname]);
  return null;
}

export default function App() {
  // Theme follows the system. The toggle only lasts for this visit: nothing is stored.
  const [theme, setTheme] = useState("auto");
  useEffect(() => { document.documentElement.dataset.theme = theme; }, [theme]);
  return (
    <>
      <a className="skip" href="#main">Skip to content</a>
      <header className="site-header">
        <div className="wrap head-row">
          <NavLink to="/" className="brand" end>RANGER 2027 <span>Manual Navigator</span></NavLink>
          <button className="btn theme" onClick={() => setTheme(theme === "dark" ? "light" : theme === "light" ? "auto" : "dark")} aria-label={`Theme: ${theme}. Click to change.`}>
            {theme === "dark" ? "Dark" : theme === "light" ? "Light" : "Auto"}
          </button>
        </div>
        <nav className="wrap nav" aria-label="Main">
          {NAV.map(([to, label, end]) => <NavLink key={to} to={to} end={end}>{label}</NavLink>)}
        </nav>
      </header>
      <main id="main" className="wrap">
        <ScrollTop />
        <Routes>
          <Route path="/" element={<SearchPage />} />
          <Route path="/rov" element={<GroupPage group="ROV" />} />
          <Route path="/float" element={<GroupPage group="Float" />} />
          <Route path="/team" element={<GroupPage group="Team" />} />
          <Route path="/topic/:tag" element={<TopicPage />} />
          <Route path="/rules" element={<RulesPage />} />
          <Route path="/rules/:id" element={<ItemPage rule />} />
          <Route path="/item/:id" element={<ItemPage />} />
          <Route path="/tasks" element={<TasksPage />} />
          <Route path="/autonomy" element={<AutonomyIndex />} />
          <Route path="/autonomy/:slug" element={<AutonomyDetail />} />
          <Route path="/changes" element={<ChangesPage />} />
          <Route path="/plan" element={<PlanPage />} />
          <Route path="/plans/b" element={<PlanDetail />} />
          <Route path="/plans" element={<Navigate to="/plans/b" replace />} />
          <Route path="/plans/a" element={<Navigate to="/plans/b" replace />} />
          <Route path="/breakdown" element={<Navigate to="/plan" replace />} />
          <Route path="/projects" element={<ProjectsPage />} />
          <Route path="/projects/:n" element={<ProjectDetail />} />
          <Route path="/slides" element={<SlidesIndex />} />
          <Route path="/slides/:deck" element={<DeckPage />} />
          <Route path="/glossary" element={<GlossaryPage />} />
          <Route path="/tables" element={<TablesPage />} />
          <Route path="/about" element={<AboutPage />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
      <footer className="site-footer">
        <div className="wrap">
          <p><strong>Unofficial study aid.</strong> The MATE manual is the authority. Competition manuals by the MATE ROV Competition, <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/" target="_blank" rel="noopener noreferrer">CC BY-NC-ND 4.0</a>. No AI, accounts or tracking: search runs in your browser. <a href="#/about">About</a></p>
        </div>
      </footer>
    </>
  );
}

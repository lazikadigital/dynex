import { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import { getStoredTheme, toggleTheme, type Theme } from "../../theme/theme";
import { paths } from "../../routes";

const linkClass = ({ isActive }: { isActive: boolean }) =>
  [
    "rounded-md px-3 py-2 text-sm font-medium transition-colors",
    isActive
      ? "bg-[var(--color-accent)] text-white"
      : "text-[var(--color-text)] hover:opacity-80",
  ].join(" ");

export function AppShell() {
  const [theme, setTheme] = useState<Theme>(() => getStoredTheme());

  function onToggleTheme() {
    setTheme((prev) => toggleTheme(prev));
  }

  return (
    <div className="flex min-h-screen flex-col bg-(--color-bg) text-(--color-text)">
      <header
        className="border-b bg-(--color-surface)"
        style={{ borderColor: "var(--color-border)" }}
      >
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3">
          <div>
            <p className="text-lg font-semibold tracking-tight">DynexLab</p>
            <p className="text-xs text-(--color-muted)">
              Interactive scientific simulator
            </p>
          </div>

          <div className="flex items-center gap-2">
            <nav aria-label="Main">
              <ul className="flex items-center gap-1">
                <li>
                  <NavLink to={paths.home} end className={linkClass}>
                    Home
                  </NavLink>
                </li>
                <li>
                  <NavLink to={paths.massSpring} className={linkClass}>
                    Mass–Spring
                  </NavLink>
                </li>
              </ul>
            </nav>

            <button
              type="button"
              onClick={onToggleTheme}
              className="rounded-md border px-3 py-2 text-sm font-medium"
              style={{ borderColor: "var(--color-border)" }}
              aria-label={
                theme === "light" ? "Switch to dark theme" : "Switch to light theme"
              }
            >
              {theme === "light" ? "Dark" : "Light"}
            </button>
          </div>
        </div>
      </header>

      <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6">
        <Outlet />
      </main>

      <footer
        className="border-t py-3 text-center text-xs text-(--color-muted)"
        style={{ borderColor: "var(--color-border)" }}
      >
        DynexLab — mass–spring–damper first
      </footer>
    </div>
  );
}

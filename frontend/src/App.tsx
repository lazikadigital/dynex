import { BrowserRouter, Routes, Route } from "react-router-dom";
import { AppShell } from "./components/layout/AppShell";
import { HomePage } from "./pages/HomePage";
import { MassSpringPage } from "./features/mass-spring/MassSpringPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import { paths } from "./routes";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path={paths.home} element={<AppShell />}>
          <Route index element={<HomePage />} />
          <Route path={paths.massSpring} element={<MassSpringPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

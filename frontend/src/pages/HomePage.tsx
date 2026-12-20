import { Link } from "react-router-dom";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import { paths } from "../routes"

export function HomePage() {
  useDocumentTitle("Experiments | DynexLab");
  
  return (
    <div className="space-y-6">
      <section>
        <h1 className="text-2xl font-semibold">Experiments</h1>
        <p className="mt-1 max-w-2xl text-slate-600">
          Choose a model to configure parameters, run a simulation against the
          DynexLab API, and inspect the response.
        </p>
      </section>

      <Link
        to={paths.massSpring}
        className="block max-w-md rounded-lg border border-slate-200 bg-white p-4 shadow-sm transition hover:border-blue-300 hover:shadow"
      >
        <h2 className="font-medium text-slate-900">Mass–spring–damper</h2>
        <p className="mt-1 text-sm text-slate-600">
          Free, step, harmonic, and impulse forcing with metrics and time
          series.
        </p>
      </Link>
    </div>
  );
}

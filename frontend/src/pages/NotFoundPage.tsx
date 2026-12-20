import { Link } from "react-router-dom";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import { paths } from '../routes'

export function NotFoundPage() {
  useDocumentTitle("Not found | DynexLab");
  
  return (
    <div className="p-6">
      <h1 className="text-xl font-semibold">Page not found</h1>
      <Link className="text-blue-600 hover:text-blue-700" to={paths.home}>
        Back to home
      </Link>
    </div>
  );
}

import { useState } from "react";
import { postSimulate } from "../../api/client";
import type { ForceConfig, SimulationRequest, SimulationResponse } from "../../types/simulation";
import { SimForm } from "./SimForm";
import type { FormState, FieldErrors } from "./SimForm"
import { ResponseChart } from "./ResponseChart";
import { useDocumentTitle } from "../../hooks/useDocumentTitle";

function fmt(n: number, digits = 4): string {
  if (!Number.isFinite(n)) return "—.—";
  return n.toFixed(digits);
}

function toForceConfig(form: FormState): ForceConfig {
  switch (form.forceMode) {
    case "free":
      return { mode: "free" };
    case "step":
      return { mode: "step", F0: form.F0, t_step: form.t_step };
    case "harmonic":
      return {
        mode: "harmonic",
        F0: form.F0,
        omega: form.omega,
        phase: form.phase,
      };
    case "impulse":
      return {
        mode: "impulse",
        J: form.J,
        t_hit: form.t_hit,
        duration: form.duration,
      };
  }
}

const initialForm: FormState = {
  m: 1,
  k: 4,
  c: 0.5,
  x0: 1,
  v0: 0,
  t_start: 0,
  t_end: 15,
  n_points: 501,
  forceMode: "free",
  F0: 1,
  t_step: 0,
  omega: 2,
  phase: 0,
  J: 1,
  t_hit: 1,
  duration: 0.05,
};

function validate(form: FormState): FieldErrors {
  const e: FieldErrors = {};
  if (!(form.m > 0)) e.m = "Mass must be greater than 0";
  if (!(form.k > 0)) e.k = "Stiffness must be greater than 0";
  if (form.c < 0) e.c = "Damping must be ≥ 0";
  if (!(form.t_end > form.t_start)) e.t_end = "End time must be greater than start";
  if (form.n_points < 3) e.n_points = "Use at least 3 points";
  if (form.forceMode === "step" || form.forceMode === "harmonic") {
    if (!Number.isFinite(form.F0)) {
      e.F0 = "F₀ must be a finite number";
    }
  }
  if (form.forceMode === "harmonic" && !(form.omega > 0)) {
    e.omega = "Driving frequency must be greater than 0";
  }
  if (form.forceMode === "impulse") {
    if (!(form.duration > 0)) e.duration = "Pulse duration must be greater than 0";
    if (form.t_hit < form.t_start) e.t_hit = "t_hit should be ≥ t_start";
  }
  return e;
}

export function MassSpringPage() {
  useDocumentTitle("Mass–spring–damper | DynexLab");
  const [form, setForm] = useState<FormState>(initialForm);
  const [fieldErrors, setFieldErrors] = useState<FieldErrors>({});
  const [requestError, setRequestError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<SimulationResponse | null>(null);

  async function handleSubmit() {
    const next = validate(form);
    setFieldErrors(next);
    setRequestError(null);
    if (Object.keys(next).length > 0) return;
    setLoading(true);
    try {
      const body: SimulationRequest = {
        m: form.m,
        k: form.k,
        c: form.c,
        x0: form.x0,
        v0: form.v0,
        t_start: form.t_start,
        t_end: form.t_end,
        n_points: form.n_points,
        force: toForceConfig(form),
      };
      const data = await postSimulate(body);  
      setResult(data);
    } catch (err: unknown) {
      setRequestError(err instanceof Error ? err.message : "Request failed");
      setResult(null);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold">Mass–spring–damper</h1>
      <div className="grid gap-6 lg:grid-cols-2">
         <section>
          <SimForm
            form={form}
            fieldErrors={fieldErrors}
            loading={loading}
            onFormChange={setForm}
            onFieldErrorsChange={setFieldErrors}
            onSubmit={handleSubmit}
          />
          {requestError && (
            <p className="text-sm text-red-600" role="alert">
              {requestError}
            </p>
          )}
         </section>
         <section>
          {result && (
            <>
              <div className="text-sm space-y-1">
                <p>ωₙ = {fmt(result.omega_n)} rad/s</p>
                <p>ζ = {fmt(result.zeta)}</p>
                <p>Peak time = {fmt(result.peak_time)} s</p>
                <p>Overshoot = {fmt(result.overshoot)}</p>
                <p>Settling time = {fmt(result.settling_time ?? NaN)} s</p>
              </div>
              <ResponseChart
                data={result.t.map((t, i) => ({ t, x: result.x[i] }))}
              />
            </>
          )}
         </section>
      </div>
      

      
    </div>
  );
}



// FROM HERE: DO SEO, ASK ABOUT MASS-SPRING-SYSTEM ON BACKEND AND DEPLOY!
// on polishes: route names in browser tabs? routes file? robots.txt? sitemap? 

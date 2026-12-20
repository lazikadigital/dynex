export type ForceMode = "free" | "step" | "harmonic" | "impulse";

export type FormState = {
  m: number;
  k: number;
  c: number;
  x0: number;
  v0: number;
  t_start: number;
  t_end: number;
  n_points: number;
  forceMode: ForceMode;
  F0: number;
  t_step: number;
  omega: number;
  phase: number;
  J: number;
  t_hit: number;
  duration: number;
};

export type FieldErrors = Partial<Record<keyof FormState, string>>;

type SimFormProps = {
  form: FormState;
  fieldErrors: FieldErrors;
  loading: boolean;
  onFormChange: (next: FormState) => void;
  onFieldErrorsChange: (next: FieldErrors) => void;
  onSubmit: () => void;
};

export function SimForm({
  form,
  fieldErrors,
  loading,
  onFormChange,
  onFieldErrorsChange,
  onSubmit,
}: SimFormProps) {
  
  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    onSubmit(); // parent runs validate + API
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <fieldset className="space-y-2">
        <legend className="text-sm font-medium">Forcing</legend>
          {(["free", "step", "harmonic", "impulse"] as const).map((mode) => (
            <label key={mode} className="mr-4 inline-flex items-center gap-1 text-sm">
              <input
                type="radio"
                name="forceMode"
                checked={form.forceMode === mode}
                disabled={loading}
                onChange={() => {
                  onFormChange({ ...form, forceMode: mode });
                }}
              />
              {mode}
            </label>
          ))}
      </fieldset>
      {form.forceMode === "step" && (
        <p id="tip" className="text-sm text-(--color-muted)">
          Tip: for a classic step response, try x₀ = 0, v₀ = 0, t<sub>end</sub> &#8776; 20s. 
          Displacement should approach F₀ / k.    
        </p>
      )}
      <label htmlFor="mass" className="block text-sm">
        Mass m (kg)
        <input
          id="mass"
          type="number"
          step="any"
          value={form.m}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.m)}
          aria-describedby={fieldErrors.m ? "m-error" : undefined}
          onChange={(e) => {
            onFormChange({ ...form, m: Number(e.target.value) });
            onFieldErrorsChange({ ...fieldErrors, m: undefined });
          }}
          className={
            fieldErrors.m
              ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
              : "mt-1 block w-full rounded border px-2 py-1"
          }
        />
      </label>
      {fieldErrors.m && (
        <p id="m-error" className="text-sm text-red-600">
          {fieldErrors.m}
        </p>
      )}
      <label htmlFor="stiffness" className="block text-sm">
        Stiffness k (N/m)
        <input
          id="stiffness"
          type="number"
          step="any"
          value={form.k}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.k)}
          aria-describedby={fieldErrors.k ? "k-error" : undefined}
          onChange={(e) => {
            onFormChange({ ...form, k: Number(e.target.value) });
            onFieldErrorsChange({ ...fieldErrors, k: undefined });
          }}
          className={
            fieldErrors.k
              ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
              : "mt-1 block w-full rounded border px-2 py-1"
          }
        />
      </label>
      {fieldErrors.k && (
        <p id="k-error" className="text-sm text-red-600">
          {fieldErrors.k}
        </p>
      )}
      <label htmlFor="damping" className="block text-sm">
        Damping c (N·s/m)
        <input
          id="damping"
          type="number"
          step="any"
          value={form.c}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.c)}
          aria-describedby={fieldErrors.c ? "c-error" : undefined}
          onChange={(e) => {
            onFormChange({ ...form, c: Number(e.target.value) });
            onFieldErrorsChange({ ...fieldErrors, c: undefined });
          }}
          className={
            fieldErrors.c
              ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
              : "mt-1 block w-full rounded border px-2 py-1"
          }
        />
      </label>
      {fieldErrors.c && (
        <p id="c-error" className="text-sm text-red-600">
          {fieldErrors.c}
        </p>
      )}
      <label htmlFor="initial_displacement" className="block text-sm">
        Initial displacement x₀ (m)
        <input
          id="initial_displacement"
          type="number"
          step="any"
          value={form.x0}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.x0)}
          aria-describedby={undefined}
          onChange={(e) => {
            onFormChange({ ...form, x0: Number(e.target.value) });
          }}
          className={"mt-1 block w-full rounded border px-2 py-1"}
        />
      </label>
      <label htmlFor="initial_velocity" className="block text-sm">
        Initial velocity v₀ (m/s)
        <input
          id="initial_velocity"
          type="number"
          step="any"
          value={form.v0}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.v0)}
          aria-describedby={undefined}
          onChange={(e) => {
            onFormChange({ ...form, v0: Number(e.target.value) });
          }}
          className={"mt-1 block w-full rounded border px-2 py-1"}
        />
      </label>
      <label htmlFor="start_time" className="block text-sm">
        Start time t₀ (s)
        <input
          id="start_time"
          type="number"
          step="any"
          value={form.t_start}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.t_start)}
          aria-describedby={undefined}
          onChange={(e) => {
            onFormChange({ ...form, t_start: Number(e.target.value) });
          }}
          className={"mt-1 block w-full rounded border px-2 py-1"}
        />
      </label>
      <label htmlFor="end_time" className="block text-sm">
        End time t₁ (s)
        <input
          id="end_time"
          type="number"
          step="any"
          value={form.t_end}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.t_end)}
          aria-describedby={fieldErrors.t_end ? "t_end-error" : undefined}
          onChange={(e) => {
            onFormChange({ ...form, t_end: Number(e.target.value) });
            onFieldErrorsChange({ ...fieldErrors, t_end: undefined });
          }}
          className={
            fieldErrors.t_end
              ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
              : "mt-1 block w-full rounded border px-2 py-1"
          }
        />
      </label>
      {fieldErrors.t_end && (
        <p id="t_end-error" className="text-sm text-red-600">
          {fieldErrors.t_end}
        </p>
      )}
      <label htmlFor="number_of_points" className="block text-sm">
        Number of points
        <input
          id="number_of_points"
          type="number"
          step="any"
          value={form.n_points}
          disabled={loading}
          aria-invalid={Boolean(fieldErrors.n_points)}
          aria-describedby={fieldErrors.n_points ? "n_points-error" : undefined}
          onChange={(e) => {
            onFormChange({ ...form, n_points: Number(e.target.value) });
            onFieldErrorsChange({ ...fieldErrors, n_points: undefined });
          }}
          className={
            fieldErrors.n_points
              ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
              : "mt-1 block w-full rounded border px-2 py-1"
          }
        />
      </label>
      {fieldErrors.n_points && (
        <p id="n_points-error" className="text-sm text-red-600">
          {fieldErrors.n_points}
        </p>
      )}
      {form.forceMode === "step" && (
        <>
          <label htmlFor="applied_force_step" className="block text-sm">
            Applied force F₀ (N) 
            <input
              id="applied_force_step"
              type="number"
              step="any"
              value={form.F0}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.F0)}
              aria-describedby={undefined}
              onChange={(e) => {
                onFormChange({ ...form, F0: Number(e.target.value) });
              }}
              className={"mt-1 block w-full rounded border px-2 py-1"}
            />
          </label>
          <label htmlFor="t_step" className="block text-sm">
            Step time t_step (s) — force turns on at this time
            <input
              id="t_step"
              type="number"
              step="any"
              value={form.t_step}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.t_step)}
              aria-describedby={undefined}
              onChange={(e) => {
                onFormChange({ ...form, t_step: Number(e.target.value) });
              }}
              className={"mt-1 block w-full rounded border px-2 py-1"}
            />
          </label>
        </>
      )}
      {form.forceMode === "harmonic" && (
        <>   
          <label htmlFor="applied_force_harmonic" className="block text-sm">
            Applied force F₀ (N) 
            <input
              id="applied_force_harmonic"
              type="number"
              step="any"
              value={form.F0}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.F0)}
              aria-describedby={undefined}
              onChange={(e) => {
                onFormChange({ ...form, F0: Number(e.target.value) });
              }}
              className={"mt-1 block w-full rounded border px-2 py-1"}
            />
          </label>
          <label htmlFor="omega" className="block text-sm">
            Driving frequency ω (rad/s)
            <input
              id="omega"
              type="number"
              step="any"
              value={form.omega}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.omega)}
              aria-describedby={fieldErrors.omega ? "omega-error" : undefined}
              onChange={(e) => {
                onFormChange({ ...form, omega: Number(e.target.value) });
                onFieldErrorsChange({ ...fieldErrors, omega: undefined });
              }}
              className={
                fieldErrors.omega
                ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
                : "mt-1 block w-full rounded border px-2 py-1"
              }
            />
          </label>
          {fieldErrors.omega && (
          <p id="omega-error" className="text-sm text-red-600">
            {fieldErrors.omega}
          </p>
          )}
          <label htmlFor="phase" className="block text-sm">
            Phase φ (rad) 
            <input
              id="phase"
              type="number"
              step="any"
              value={form.phase}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.phase)}
              aria-describedby={undefined}
              onChange={(e) => {
                onFormChange({ ...form, phase: Number(e.target.value) });
              }}
              className={"mt-1 block w-full rounded border px-2 py-1"}
            />
          </label>
        </>
      )}
      {form.forceMode === "impulse" && (
        <>
          <label htmlFor="impulse" className="block text-sm">
            Impulse J (N·s) 
            <input
              id="impulse"
              type="number"
              step="any"
              value={form.J}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.J)}
              aria-describedby={undefined}
              onChange={(e) => {
                onFormChange({ ...form, J: Number(e.target.value) });
              }}
              className={"mt-1 block w-full rounded border px-2 py-1"}
            />
          </label>
          <label htmlFor="t_hit" className="block text-sm">
            Time of impulse t (s)
            <input
              id="t_hit"
              type="number"
              step="any"
              value={form.t_hit}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.t_hit)}
              aria-describedby={fieldErrors.t_hit ? "t-hit-error" : undefined}
              onChange={(e) => {
                onFormChange({ ...form, t_hit: Number(e.target.value) });
                onFieldErrorsChange({ ...fieldErrors, t_hit: undefined });
              }}
              className={
                fieldErrors.t_hit
                ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
                : "mt-1 block w-full rounded border px-2 py-1"
              }
            />
          </label>
          {fieldErrors.t_hit && (
          <p id="t-hit-error" className="text-sm text-red-600">
            {fieldErrors.t_hit}
          </p>
          )}
          <label htmlFor="duration" className="block text-sm">
            Duration of impulse t (s)
            <input
              id="duration"
              type="number"
              step="any"
              value={form.duration}
              disabled={loading}
              aria-invalid={Boolean(fieldErrors.duration)}
              aria-describedby={fieldErrors.duration ? "duration-error" : undefined}
              onChange={(e) => {
                onFormChange({ ...form, duration: Number(e.target.value) });
                onFieldErrorsChange({ ...fieldErrors, duration: undefined });
              }}
              className={
                fieldErrors.duration
                ? "mt-1 block w-full rounded border border-red-500 px-2 py-1"
                : "mt-1 block w-full rounded border px-2 py-1"
              }
            />
          </label>
          {fieldErrors.duration && (
          <p id="duration-error" className="text-sm text-red-600">
            {fieldErrors.duration}
          </p>
          )}
        </>
      )}
      <button type="submit" disabled={loading} className="w-1/3 md:w-1/4 rounded border px-2 py-1">
        {loading ? "Running…" : "Run simulation"}
      </button>
    </form>
  );
}


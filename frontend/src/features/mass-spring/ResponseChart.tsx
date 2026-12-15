import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from "recharts";

type Point = { t: number; x: number };

type Props = {
  data: Point[];
};

export function ResponseChart({ data }: Props) {
  if (data.length === 0) {
    return (
      <p className="text-sm text-(--color-muted)">No data to plot yet.</p>
    );
  }

  return (
    <div className="h-80 w-full rounded border border-(--color-border) bg-(--color-surface) p-2 mt-4">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data} margin={{ top: 8, right: 16, left: 8, bottom: 8 }}>
          <CartesianGrid strokeDasharray="3 3" opacity={0.4} />
          <XAxis
            dataKey="t"
            type="number"
            domain={["dataMin", "dataMax"]}
            tick={{ fontSize: 12 }}
            label={{ value: "t (s)", position: "insideBottom", offset: -2 }}
          />
          <YAxis
            dataKey="x"
            tick={{ fontSize: 12 }}
            label={{ value: "x (m)", angle: -90, position: "insideLeft" }}
          />
          <Tooltip
            formatter={(value) =>
              typeof value === "number" ? value.toFixed(4) : value
            }
            labelFormatter={(label) =>
              typeof label === "number" ? `t = ${label.toFixed(4)} s` : String(label)
            }
          />
          <Line
            type="monotone"
            dataKey="x"
            dot={false}
            stroke="var(--color-accent)"
            strokeWidth={2}
            isAnimationActive={false}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

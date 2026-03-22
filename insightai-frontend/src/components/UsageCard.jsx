// src/components/UsageCard.jsx

export default function UsageCard({ usage }) {
  // Use billable_tokens for the current "Unpaid" cost
  // Use total_tokens for the "Lifetime" counter
  const billable = usage.billable_tokens || 0;
  const total = usage.total_tokens || 0;

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      {/* Lifetime Stat */}
      <div className="bg-white p-6 rounded-2xl border border-gray-200 shadow-sm">
        <p className="text-sm text-gray-500 font-medium">Total Tokens (Lifetime)</p>
        <p className="text-3xl font-black text-gray-900">{total.toLocaleString()}</p>
      </div>

      {/* Current Billable Stat */}
      <div className="bg-blue-600 p-6 rounded-2xl shadow-lg text-white">
        <div className="flex justify-between items-start">
          <div>
            <p className="text-blue-100 text-sm font-medium">Unbilled Tokens</p>
            <p className="text-3xl font-black">{billable.toLocaleString()}</p>
          </div>
          <div className="bg-blue-500 p-2 rounded-lg">💳</div>
        </div>
        <div className="mt-4 pt-4 border-t border-blue-500/50">
          <p className="text-blue-100 text-xs uppercase tracking-wider font-bold">Estimated Current Cost</p>
          <p className="text-2xl font-mono">${(billable * 1.0).toFixed(2)}</p>
        </div>
      </div>
    </div>
  );
}
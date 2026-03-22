import React, { useState, useEffect } from "react";
import { 
  createCheckoutSession, 
  payEarlyInvoice, 
  getUsage, 
  getSessions, 
  getChats, 
  uploadDocument, 
  getDocuments,
  reportTestTokens 
} from "../services/api";

// Components
import UsageCard from "../components/UsageCard";
import SessionsList from "../components/SessionsList";
import ChatHistory from "../components/ChatHistory";

export default function Dashboard({ token, onLogout }) {
  const [activeTab, setActiveTab] = useState("overview");
  const [isRedirecting, setIsRedirecting] = useState(false);
  const [isGeneratingInvoice, setIsGeneratingInvoice] = useState(false);
  const [isSimulating, setIsSimulating] = useState(false);
  
  const [accountStatus, setAccountStatus] = useState(localStorage.getItem("account_status") || "pending_payment");
  const apiKey = localStorage.getItem("api_key") || "Key not found.";

  // State for fetched data
  const [usageData, setUsageData] = useState({ total_tokens: 0, billable_tokens: 0, current_cost: 0 });
  const [sessions, setSessions] = useState([]);
  const [documents, setDocuments] = useState([]);

  const refreshData = async () => {
    try {
      const [usage, sess, docs] = await Promise.all([
        getUsage(token),
        getSessions(token),
        getDocuments(token)
      ]);
      setUsageData(usage);
      setSessions(sess || []);
      setDocuments(docs || []);
    } catch (err) {
      console.error("Fetch Error:", err);
    }
  };

  useEffect(() => {
    // Only run this if the account is active
    if (accountStatus === "active") {
      
      // 1. Fetch immediately when the page loads
      refreshData();

      // 2. Set up a "Poller" to fetch fresh data every 5 seconds (5000 milliseconds)
      const pollingInterval = setInterval(() => {
        refreshData();
      }, 5000);

      // 3. CLEANUP: This is critical! It stops the polling if the user logs out or leaves the page.
      return () => clearInterval(pollingInterval);
    }
  }, [accountStatus, token]);

  const handleSimulate = async () => {
    setIsSimulating(true);
    try {
      await reportTestTokens(token);
      await refreshData();
    } catch (err) {
      alert("Simulation failed: " + err.message);
    } finally {
      setIsSimulating(false);
    }
  };

  const handlePayEarly = async () => {
    try {
      setIsGeneratingInvoice(true);
      const data = await payEarlyInvoice(token);
      window.location.href = data.payment_url;
    } catch (err) {
      alert(err.message);
    } finally {
      setIsGeneratingInvoice(false);
    }
  };

  if (accountStatus !== "active") {
    // ... (Keep your existing activation/payment return block here)
    return null; 
  }

  return (
    <div className="flex h-screen bg-gray-50 font-sans text-gray-900">
      {/* Sidebar */}
      <aside className="w-64 bg-white border-r border-gray-200 flex flex-col">
        <div className="p-6 border-b border-gray-100 text-2xl font-black text-blue-600">InsightAI</div>
        <nav className="flex-1 p-4 space-y-2">
          <button onClick={() => setActiveTab("overview")} className={`w-full text-left px-4 py-3 rounded-xl font-medium ${activeTab === "overview" ? "bg-blue-50 text-blue-700" : "text-gray-600 hover:bg-gray-100"}`}>Overview</button>
          <button onClick={() => setActiveTab("knowledge")} className={`w-full text-left px-4 py-3 rounded-xl font-medium ${activeTab === "knowledge" ? "bg-blue-50 text-blue-700" : "text-gray-600 hover:bg-gray-100"}`}>Knowledge Base</button>
          <button onClick={() => setActiveTab("conversations")} className={`w-full text-left px-4 py-3 rounded-xl font-medium ${activeTab === "conversations" ? "bg-blue-50 text-blue-700" : "text-gray-600 hover:bg-gray-100"}`}>Conversations</button>
          <button onClick={() => setActiveTab("integration")} className={`w-full text-left px-4 py-3 rounded-xl font-medium ${activeTab === "integration" ? "bg-blue-50 text-blue-700" : "text-gray-600 hover:bg-gray-100"}`}>Integration</button>
        </nav>
        <button onClick={onLogout} className="m-4 p-3 text-red-600 hover:bg-red-50 rounded-xl font-medium text-left">Log Out</button>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto p-8">
        <div className="max-w-5xl mx-auto">
          
          {/* OVERVIEW */}
          {activeTab === "overview" && (
            <div className="space-y-6">
              <div className="flex justify-between items-center">
                <h2 className="text-2xl font-bold">Overview</h2>
                <div className="flex gap-2">
                  <button onClick={handleSimulate} disabled={isSimulating} className="bg-purple-600 text-white px-4 py-2 rounded-lg font-bold text-sm">
                    {isSimulating ? "..." : "Simulate 500 Tokens"}
                  </button>
                  <button onClick={handlePayEarly} disabled={isGeneratingInvoice} className="bg-gray-900 text-white px-4 py-2 rounded-lg font-bold text-sm">
                    {isGeneratingInvoice ? "..." : "Pay Balance Early"}
                  </button>
                </div>
              </div>
              <UsageCard usage={usageData} />
              <SessionsList sessions={sessions} />
            </div>
          )}

          {/* KNOWLEDGE BASE */}
          {activeTab === "knowledge" && (
            <div className="space-y-6">
              <h2 className="text-2xl font-bold">Knowledge Base</h2>
              <div className="bg-white p-6 rounded-xl border border-gray-200">
                <input type="file" onChange={async (e) => {
                  if(e.target.files[0]) {
                    await uploadDocument(token, e.target.files[0]);
                    refreshData();
                  }
                }} className="mb-4 block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100" />
                <div className="border-t pt-4">
                  <h4 className="font-bold mb-2">My Documents ({documents.length})</h4>
                  {documents.length > 0 ? (
                    documents.map((doc, i) => <div key={i} className="text-sm py-2 border-b">📄 {doc.filename || doc.name}</div>)
                  ) : (
                    <p className="text-gray-400 italic">No documents uploaded.</p>
                  )}
                </div>
              </div>
            </div>
          )}

          {/* CONVERSATIONS */}
          {activeTab === "conversations" && (
            <div className="space-y-6">
              <h2 className="text-2xl font-bold">Chat History</h2>
              <ChatHistory token={token} sessions={sessions} />
            </div>
          )}

          {/* INTEGRATION (WITH DIRECT LINK) */}
          {activeTab === "integration" && (
            <div className="bg-white p-8 rounded-2xl border border-gray-200 shadow-sm">
              <h2 className="text-2xl font-bold mb-4">Integration</h2>
              
              <div className="mb-8">
                <label className="block text-sm font-semibold text-gray-700 mb-2">Embed Script</label>
                <div className="relative group">
                  <pre className="bg-gray-900 text-green-400 p-6 rounded-xl text-xs font-mono overflow-x-auto">
{`<script 
  src="http://localhost:8000/static/widget.js" 
  data-api-key="${apiKey}"
></script>`}
                  </pre>
                  <button 
                    onClick={() => {
                      navigator.clipboard.writeText(`<script src="http://localhost:8000/static/widget.js" data-api-key="${apiKey}"></script>`);
                      alert("Snippet copied!");
                    }}
                    className="absolute top-4 right-4 bg-white/10 hover:bg-white/20 text-white text-[10px] px-3 py-1 rounded border border-white/20"
                  >
                    COPY
                  </button>
                </div>
              </div>

              <div className="pt-6 border-t border-gray-100">
                <h3 className="text-lg font-bold mb-2">Direct Testing Link</h3>
                <p className="text-sm text-gray-500 mb-4">Open this URL to test your chat widget in a new browser tab:</p>
                <a 
                  href={`http://localhost:8000/static/widget.html?api_key=${apiKey}`} 
                  target="_blank" 
                  rel="noreferrer"
                  className="inline-flex items-center gap-2 bg-blue-50 text-blue-700 px-4 py-2 rounded-lg font-semibold hover:bg-blue-100 transition"
                >
                  Launch Test Page ↗
                </a>
              </div>
            </div>
          )}

        </div>
      </main>
    </div>
  );
}
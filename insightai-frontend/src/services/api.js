const BASE_URL = "http://localhost:8000";

// --- AUTHENTICATION ---

export const login = async (email, password) => {
  const res = await fetch(`${BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });

  const data = await res.json();
  if (!res.ok) {
    throw new Error(data.detail || data.message || "Invalid credentials");
  }
  return data;
};

export const signup = async (company_name, email, password) => {
  const res = await fetch(`${BASE_URL}/auth/signup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ company_name, email, password }),
  });

  const data = await res.json();
  if (!res.ok) {
    throw new Error(data.detail || data.message || "Signup failed");
  }
  return data;
};

// --- DASHBOARD & USAGE ---

export const getUsage = async (token) => {
  try {
    const res = await fetch(`${BASE_URL}/dashboard/usage`, {
      method: "GET",
      headers: {
        "Authorization": `Bearer ${token}`,
        "Content-Type": "application/json"
      }
    });

    if (!res.ok) {
      throw new Error("Failed to fetch usage data");
    }
    
    return await res.json();
  } catch (error) {
    console.error("API GET_USAGE ERROR:", error);
    // Return safe default values if the backend fails
    return { total_tokens: 0, billable_tokens: 0, current_cost: 0 };
  }
};

export const getSessions = async (token) => {
  const res = await fetch(`${BASE_URL}/dashboard/sessions`, {
    headers: { "Authorization": `Bearer ${token}` }
  });
  return await res.json();
};

export const getChats = async (token, session_id) => {
  const res = await fetch(`${BASE_URL}/dashboard/chats/${session_id}`, {
    headers: { "Authorization": `Bearer ${token}` }
  });
  return await res.json();
};

// --- DOCUMENTS ---

export const uploadDocument = async (token, file) => {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${BASE_URL}/documents/upload-document`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${token}` 
    },
    body: formData,
  });

  const data = await res.json();
  if (!res.ok) {
    throw new Error(data.detail || "Upload failed");
  }
  return data;
};

export const getDocuments = async (token) => {
  const res = await fetch(`${BASE_URL}/documents/`, {
    headers: { "Authorization": `Bearer ${token}` }
  });
  
  if (!res.ok) {
    throw new Error("Failed to fetch documents");
  }
  return await res.json();
};

// --- BILLING & STRIPE ---

export const createCheckoutSession = async (token) => {
  const response = await fetch(`${BASE_URL}/billing/create-checkout-session`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json"
    }
  });
  if (!response.ok) throw new Error("Failed to create checkout session");
  return response.json();
};

export const payEarlyInvoice = async (token) => {
  const response = await fetch(`${BASE_URL}/billing/pay-early`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json"
    }
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Failed to generate invoice");
  return data;
};

export const createCustomerPortalSession = async (token) => {
  const response = await fetch(`${BASE_URL}/billing/customer-portal`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json"
    }
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Failed to load portal");
  return data;
};

export const reportTestTokens = async (token) => {
  const response = await fetch(`${BASE_URL}/billing/simulate-token-usage`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${token}`
    }
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Simulation failed");
  return data;
};
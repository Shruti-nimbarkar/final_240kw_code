import api from "./api"



/**
 * DASHBOARD LIST API
 */
export const getAllSimulationRequests = async () => {
  const res = await api.get("/simulation-request")
  return res.data
}

/**
 * -------------------------------------------------------------
 * 1️⃣ START SIMULATION REQUEST
 * -------------------------------------------------------------
 */
export const startSimulationRequest = async () => {
  const res = await api.post("/simulation-request/")
  return res.data   // { id, status, progress }
}

/**
 * -------------------------------------------------------------
 * 2️⃣ SAVE PRODUCT DETAILS
 * -------------------------------------------------------------
 */
export const saveSimulationProductDetails = async (id, data) => {
  const res = await api.post(`/simulation-request/${id}/product`, data)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 3️⃣ SAVE TECHNICAL DOCUMENTS
 * -------------------------------------------------------------
 */
export const saveSimulationTechnicalDocuments = async (id, data) => {
  const res = await api.post(`/simulation-request/${id}/documents`, data)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 4️⃣ SAVE SIMULATION DETAILS
 * -------------------------------------------------------------
 */
export const saveSimulationDetails = async (id, data) => {
  const res = await api.post(`/simulation-request/${id}/details`, data)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 5️⃣ SUBMIT REQUEST
 * -------------------------------------------------------------
 */
export const submitSimulationRequest = async (id) => {
  const res = await api.post(`/simulation-request/${id}/submit`)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 6️⃣ FETCH FULL REQUEST
 * -------------------------------------------------------------
 */
export const fetchFullSimulationRequest = async (id) => {
  const res = await api.get(`/simulation-request/${id}/full`)
  return res.data
}

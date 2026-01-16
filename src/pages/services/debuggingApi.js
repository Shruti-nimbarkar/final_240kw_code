import api from "./api"


/**
 * DASHBOARD LIST API
 * Returns ALL debugging requests
 */
// DASHBOARD LIST API
export const getAllDebuggingRequests = async () => {
  const res = await api.get("/debugging-request")
  return res.data
}


/**
 * -------------------------------------------------------------
 * 1️⃣ CREATE NEW DEBUGGING REQUEST
 * -------------------------------------------------------------
 */
export const startDebuggingRequest = async () => {
  const res = await api.post("/debugging-request/")
  return res.data   // { id, status, progress }
}

/**
 * -------------------------------------------------------------
 * 2️⃣ SAVE PRODUCT DETAILS (JSON)
 * -------------------------------------------------------------
 */
export const saveDebugProductDetails = async (id, data) => {
  const res = await api.post(`/debugging-request/${id}/product`, data)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 3️⃣ UPLOAD TECHNICAL DOCUMENTS
 * -------------------------------------------------------------
 */
export const uploadDebugDocuments = async (id, files) => {
  const formData = new FormData()

  files.forEach(file => {
    if (file) formData.append("files", file)
  })

  const res = await api.post(
    `/debugging-request/${id}/documents`,
    formData
  )

  return res.data
}

/**
 * -------------------------------------------------------------
 * 4️⃣ ISSUE REVIEW + REPORT UPLOAD
 * -------------------------------------------------------------
 */
export const saveDebugIssueReview = async (id, issue) => {
  const formData = new FormData()

  formData.append("data", JSON.stringify(issue.data || {}))

  if (issue.reports?.length) {
    issue.reports.forEach(file => {
      if (file) formData.append("reports", file)
    })
  }

  const res = await api.post(
    `/debugging-request/${id}/issue-review`,
    formData
  )

  return res.data
}

/**
 * -------------------------------------------------------------
 * 5️⃣ SUBMIT REQUEST
 * -------------------------------------------------------------
 */
export const submitDebuggingRequest = async (id) => {
  const res = await api.post(`/debugging-request/${id}/submit`)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 6️⃣ FETCH REQUEST (DASHBOARD SAFE)
 * -------------------------------------------------------------
 * Used by dashboard list
 */
export const fetchDebugRequest = async (id) => {
  const res = await api.get(`/debugging-request/${id}`)
  return res.data
}

/**
 * -------------------------------------------------------------
 * 7️⃣ FETCH FULL REQUEST
 * -------------------------------------------------------------
 * Used by details / review pages
 */
export const fetchFullDebuggingRequest = async (id) => {
  const res = await api.get(`/debugging-request/${id}/full`)
  return res.data
}

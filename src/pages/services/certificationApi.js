import api from "./api"

/* =====================================
   LIST – FOR DASHBOARD (LIKE CALIBRATION)
   ===================================== */
export const getAllCertificationRequests = async () => {
  const res = await api.get("/certification-request/")
  return res.data.requests
}

/* =====================================
   GET SINGLE REQUEST BY ID (OPTIONAL)
   ===================================== */
// (Calibration has by-id/CAL-1; here we keep numeric ID)
export const getCertificationRequestById = async (id) => {
  const res = await api.get(`/certification-request/${id}`)
  return res.data
}

/* =====================================
   START NEW CERTIFICATION REQUEST
   ===================================== */
export const startCertificationRequest = async () => {
  const res = await api.post("/certification-request/")
  return res.data   // { id, status }
}

/* =====================================
   SAVE CERTIFICATION DETAILS
   ===================================== */
export const saveCertificationDetails = (id, data) =>
  api.post(`/certification-request/${id}/details`, data)

/* =====================================
   UPLOAD CERTIFICATION DOCUMENTS
   ===================================== */
export const uploadCertificationDocuments = (id, formData) =>
  api.post(
    `/certification-request/${id}/upload-documents`,
    formData,
    {
      headers: { "Content-Type": "multipart/form-data" }
    }
  )

/* =====================================
   SAVE LAB SELECTION AS DRAFT
   ===================================== */
export const saveCertificationLabSelectionDraft = (id, data) =>
  api.post(`/certification-request/${id}/lab-selection/draft`, data)

/* =====================================
   FINAL SUBMIT (CRITICAL – LIKE CALIBRATION)
   ===================================== */
export const submitCertificationRequest = (id, data) =>
  api.post(`/certification-request/${id}/submit`, data)

/* =====================================
   FETCH FULL REQUEST (EDIT / VIEW)
   ===================================== */
export const fetchFullCertificationRequest = (id) =>
  api.get(`/certification-request/${id}/full`)
     .then(res => res.data)

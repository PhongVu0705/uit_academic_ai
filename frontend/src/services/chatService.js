// Cấu hình URL backend - Thay đổi URL này theo backend của bạn
const BACKEND_API_URL = "http://localhost:5000/api/chat";

/**
 * Gửi tin nhắn đến backend và nhận phản hồi
 * @param {string} message - Tin nhắn từ người dùng
 * @returns {Promise<Object>} - Phản hồi từ backend
 */
export const sendMessageToBackend = async (message) => {
  try {
    const response = await fetch(BACKEND_API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message: message,
        timestamp: new Date().toISOString(),
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return {
      success: true,
      data: data,
    };
  } catch (error) {
    console.error("Error calling backend:", error);
    return {
      success: false,
      error: error.message,
    };
  }
};

/**
 * Gửi feedback từ người dùng
 * @param {Object} feedbackData - Dữ liệu feedback {name, email, question}
 * @returns {Promise<Object>} - Kết quả gửi feedback
 */
export const sendFeedback = async (feedbackData) => {
  try {
    const response = await fetch(`${BACKEND_API_URL}/feedback`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        ...feedbackData,
        timestamp: new Date().toISOString(),
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return {
      success: true,
      data: data,
    };
  } catch (error) {
    console.error("Error sending feedback:", error);
    return {
      success: false,
      error: error.message,
    };
  }
};

/**
 * Cấu hình URL backend (cho phép thay đổi động nếu cần)
 * @param {string} url - URL mới của backend
 */
export const setBackendUrl = (url) => {
  BACKEND_API_URL = url;
};

export default {
  sendMessageToBackend,
  sendFeedback,
  setBackendUrl,
};

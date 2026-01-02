import { useState } from "react";
import "./App.css";
import ChatPage from "./pages/ChatPage";
import AboutPage from "./pages/AboutPage";
import { sendMessageToBackend } from "./services/chatService";

function App() {
  const [messages, setMessages] = useState([]);
  const [inputText, setInputText] = useState("");
  const [currentChat, setCurrentChat] = useState("Chat mới");
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [chatHistory, setChatHistory] = useState([]);
  const [showAbout, setShowAbout] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const handleSend = async () => {
    if (inputText.trim() === "" || isLoading) return;

    const userMessage = {
      text: inputText,
      sender: "user",
      time: new Date().toLocaleTimeString("vi-VN", {
        hour: "2-digit",
        minute: "2-digit",
      }),
    };

    setMessages([...messages, userMessage]);

    // Lưu vào lịch sử nếu là tin nhắn đầu tiên
    if (messages.length === 0) {
      const chatTitle =
        inputText.length > 40 ? inputText.substring(0, 40) + "..." : inputText;
      const newChat = {
        id: Date.now(),
        name: chatTitle,
        category: "today",
        timestamp: new Date(),
      };
      setChatHistory([newChat, ...chatHistory]);
      setCurrentChat(chatTitle);
    }

    const userQuestion = inputText;
    setInputText("");
    setIsLoading(true);

    try {
      // Gọi API backend thông qua service
      const result = await sendMessageToBackend(userQuestion);

      if (
        result.success &&
        result.data.response &&
        result.data.response.trim() !== ""
      ) {
        const botResponse = {
          text: result.data.response,
          sender: "bot",
          time: new Date().toLocaleTimeString("vi-VN", {
            hour: "2-digit",
            minute: "2-digit",
          }),
        };
        setMessages((prev) => [...prev, botResponse]);
      } else {
        // Không có câu trả lời - hiển thị thông báo
        const noAnswerMessage = {
          text: "Xin lỗi, tôi không tìm thấy câu trả lời phù hợp. Vui lòng thử lại với câu hỏi khác.",
          sender: "bot",
          time: new Date().toLocaleTimeString("vi-VN", {
            hour: "2-digit",
            minute: "2-digit",
          }),
        };
        setMessages((prev) => [...prev, noAnswerMessage]);
      }
    } catch (error) {
      console.error("Error in handleSend:", error);

      // Hiển thị thông báo lỗi cho user
      const errorMessage = {
        text: "Xin lỗi, đã có lỗi xảy ra khi kết nối với server. Vui lòng thử lại sau.",
        sender: "bot",
        time: new Date().toLocaleTimeString("vi-VN", {
          hour: "2-digit",
          minute: "2-digit",
        }),
        isError: true,
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleNewChat = () => {
    setMessages([]);
    setCurrentChat("Chat mới");
  };

  return (
    <div className="App">
      <ChatPage
        messages={messages}
        inputText={inputText}
        setInputText={setInputText}
        handleSend={handleSend}
        handleKeyPress={handleKeyPress}
        currentChat={currentChat}
        sidebarOpen={sidebarOpen}
        setSidebarOpen={setSidebarOpen}
        chatHistory={chatHistory}
        setCurrentChat={setCurrentChat}
        handleNewChat={handleNewChat}
        setShowAbout={setShowAbout}
        isLoading={isLoading}
      />
      <AboutPage showAbout={showAbout} setShowAbout={setShowAbout} />
    </div>
  );
}

export default App;

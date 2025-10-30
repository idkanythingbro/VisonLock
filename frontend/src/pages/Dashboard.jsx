import { useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";
import FaceCapture from "../components/FaceCapture";

export default function Dashboard() {
  const navigate = useNavigate();
  const [mode, setMode] = useState("verify");

  useEffect(() => {
    if (!localStorage.getItem("token")) navigate("/login");
  }, []);

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="flex flex-col items-center p-8">
      <h1 className="text-3xl font-bold mb-6">VisionLock Dashboard</h1>

      <div className="flex space-x-4 mb-4">
        <button
          onClick={() => setMode("enroll")}
          className={`px-4 py-2 rounded ${
            mode === "enroll" ? "bg-green-600 text-white" : "bg-gray-200"
          }`}
        >
          Enroll Mode
        </button>
        <button
          onClick={() => setMode("verify")}
          className={`px-4 py-2 rounded ${
            mode === "verify" ? "bg-blue-600 text-white" : "bg-gray-200"
          }`}
        >
          Verify Mode
        </button>
      </div>

      <FaceCapture mode={mode} />

      <button
        onClick={handleLogout}
        className="mt-8 bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded"
      >
        Logout
      </button>
    </div>
  );
}

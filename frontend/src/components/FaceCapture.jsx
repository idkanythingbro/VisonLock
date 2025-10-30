import React, { useRef, useState } from "react";
import Webcam from "react-webcam";
import API from "../api/api";

export default function FaceCapture({ mode = "verify" }) {
  const webcamRef = useRef(null);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const capture = async () => {
    const imageSrc = webcamRef.current.getScreenshot();
    if (!imageSrc) {
      setMessage("No image captured");
      return;
    }

    setLoading(true);
    try {
      // Convert base64 → file
      const blob = await fetch(imageSrc).then((res) => res.blob());
      const formData = new FormData();
      formData.append("file", blob, "face.jpg");

      const endpoint = mode === "enroll" ? "/face/enroll" : "/face/verify";
      const res = await API.post(endpoint, formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      if (mode === "enroll") {
        setMessage(res.data.message || "Face enrolled successfully ✅");
      } else {
        setMessage(
          res.data.verified
            ? `✅ Verified! (similarity: ${res.data.similarity.toFixed(2)})`
            : "❌ Not recognized"
        );
      }
    } catch (err) {
      setMessage(err.response?.data?.detail || "Error connecting to server");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col items-center space-y-4">
      <Webcam
        ref={webcamRef}
        screenshotFormat="image/jpeg"
        width={320}
        height={240}
        videoConstraints={{ facingMode: "user" }}
        className="rounded-lg shadow-md border border-gray-300"
      />
      <button
        onClick={capture}
        disabled={loading}
        className={`px-4 py-2 rounded text-white ${
          mode === "enroll" ? "bg-green-500" : "bg-blue-500"
        } hover:opacity-90`}
      >
        {loading ? "Processing..." : mode === "enroll" ? "Enroll Face" : "Verify Face"}
      </button>
      <p className="text-gray-700">{message}</p>
    </div>
  );
}

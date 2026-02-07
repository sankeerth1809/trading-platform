import { useEffect, useState } from "react";

function App() {
  const [message, setMessage] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/")
      .then((res) => res.json())
      .then((data) => setMessage(data.status));
  }, []);

  return (
    <div>
      <h1>Trading Platform</h1>
      <p>API Status: {message}</p>
    </div>
  );
}

export default App;

import { useEffect, useState } from "react";
import CandleChart from "./components/Chart/CandleChart";

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/market/data?symbol=TCS.NS&period=6mo")
      .then((res) => res.json())
      .then((result) => setData(result.data));
  }, []);

  return (
    <div>
      <h1>Trading Platform</h1>
      <CandleChart data={data} />
    </div>
  );
}

export default App;

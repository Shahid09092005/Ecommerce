import { useState, useEffect } from "react";

export const App = () => {
  const [message, setMessage] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api") // backend localhost server
      .then((response) => response.json())
      // we are getting a responseObject that contain multiple things like status,body etc , response.json() convert into javascirpt object and below it take it's take object and getting message from response.json())
      .then((data) => setMessage(data.message))
      .catch((error) => console.error("Error fetching message:", error));
  }, []);

  return (
    <>
      <h2 className="bg-amber-300">Message from backend</h2>
      <h6>{message}</h6>
    </>
  );
};

export default App;

// backend run " http://127.0.0.1:8000/"

import FlightSearchForm from "./components/FlightSearchForm";
import "./App.css";

import { searchFlights } from "./api/flights";


searchFlights({
  origin: "JFK",
  destination: "LAX",
  date: "2024-03-15",
})
.then(console.log)
.catch(console.error);

function App() {
  return (
    <main className="app">
      <h1>SkyPath Flight Search</h1>
      <FlightSearchForm />
    </main>
  );
}

export default App;
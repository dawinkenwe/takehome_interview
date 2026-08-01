import { useState } from "react";

import SearchForm from "./components/SearchForm";
import { searchFlights } from "./api/flights";


function App() {

  const [results, setResults] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);


  async function handleSearch(criteria) {

    setLoading(true);
    setError("");
    setResults([]);


    try {
      const response = await searchFlights(
        criteria
      );

      setResults(
        response.itineraries
      );

    } catch (err) {

      setError(
        err.message
      );

    } finally {

      setLoading(false);

    }
  }


  return (
    <div>

      <h1>
        SkyPath Flight Search
      </h1>


      <SearchForm
        onSearch={handleSearch}
      />


      {loading && (
        <p>
          Searching flights...
        </p>
      )}


      {error && (
        <p>
          {error}
        </p>
      )}


      {!loading &&
        !error &&
        results.length === 0 && (
          <p>
            No flights found.
          </p>
        )
      }


      {results.map(
        (itinerary, index) => (
          <div key={index}>
            Found itinerary
          </div>
        )
      )}

    </div>
  );
}


export default App;
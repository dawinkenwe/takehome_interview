import { useState } from "react";

import SearchForm from "./components/SearchForm";
import { searchFlights } from "./api/flights";
import SearchResults from "./components/SearchResults";


function App() {

  const [results, setResults] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [hasSearched, setHasSearched] = useState(false);


async function handleSearch(criteria) {

  setHasSearched(true);

  setLoading(true);
  setError("");
  setResults([]);

  try {

    const response =
      await searchFlights(criteria);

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
    <div className="app">
      <div className="container">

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

        {hasSearched &&
          !loading &&
          !error &&
          results.length === 0 && (
            <p>
              No flights found.
            </p>
        )}


      <SearchResults
        itineraries={results}
      />
      </div>

    </div>
  );
}


export default App;
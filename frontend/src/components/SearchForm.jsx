import { useState } from "react";


export default function SearchForm({
  onSearch,
}) {
  const [origin, setOrigin] = useState("");
  const [destination, setDestination] = useState("");
  const [date, setDate] = useState("");

  const [error, setError] = useState("");


  function handleSubmit(event) {
    event.preventDefault();

    setError("");


    const cleanOrigin = origin.trim().toUpperCase();
    const cleanDestination = destination.trim().toUpperCase();


    if (!cleanOrigin || !cleanDestination || !date) {
      setError(
        "Please enter origin, destination, and date."
      );
      return;
    }


    if (cleanOrigin.length !== 3) {
      setError(
        "Origin must be a 3-letter airport code."
      );
      return;
    }


    if (cleanDestination.length !== 3) {
      setError(
        "Destination must be a 3-letter airport code."
      );
      return;
    }


    if (cleanOrigin === cleanDestination) {
      setError(
        "Origin and destination cannot be the same."
      );
      return;
    }


    onSearch({
      origin: cleanOrigin,
      destination: cleanDestination,
      date,
    });
  }


  return (
    <form onSubmit={handleSubmit}>

      <div className="form-group">
        <label>
          Origin
        </label>

        <input
          type="text"
          value={origin}
          onChange={(e) =>
            setOrigin(e.target.value)
          }
          placeholder="JFK"
          maxLength={3}
        />
      </div>


      <div className="form-group">
        <label>
          Destination
        </label>

        <input
          type="text"
          value={destination}
          onChange={(e) =>
            setDestination(e.target.value)
          }
          placeholder="LAX"
          maxLength={3}
        />
      </div>


      <div className="form-group">
        <label>
          Date
        </label>

        <input
          type="date"
          value={date}
          onChange={(e) =>
            setDate(e.target.value)
          }
        />
      </div>


      {error && (
        <p>
          {error}
        </p>
      )}


      <button type="submit" className="search-button">
        Search Flights
      </button>

    </form>
  );
}
import ItineraryCard from "./ItineraryCard";


export default function SearchResults({
  itineraries,
}) {

  if (itineraries.length === 0) {
    return (
      <p>
        No flights found.
      </p>
    );
  }


  return (
    <div>

      <h2>
        Available Flights
      </h2>


      {itineraries.map(
        (itinerary, index) => (
          <ItineraryCard
            key={index}
            itinerary={itinerary}
          />
        )
      )}

    </div>
  );
}
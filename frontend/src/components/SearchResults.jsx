import ItineraryCard from "./ItineraryCard";


export default function SearchResults({
  itineraries,
}) {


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
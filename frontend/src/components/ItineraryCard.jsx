export default function ItineraryCard({
  itinerary,
}) {
  return (
    <div>

      <h3>
        Flight option
      </h3>


      {itinerary.segments.map(
        (segment, index) => (
          <div key={index}>

            <p>
              <strong>
                {segment.flight_number}
              </strong>{" "}
              {segment.airline}
            </p>


            <p>
              {segment.origin}
              {" → "}
              {segment.destination}
            </p>


            <p>
              Departure:{" "}
              {segment.departure_time}
            </p>


            <p>
              Arrival:{" "}
              {segment.arrival_time}
            </p>


            {index < itinerary.layovers.length && (
              <p>
                Layover:{" "}
                {itinerary.layovers[index]}
                {" minutes"}
              </p>
            )}

          </div>
        )
      )}


      <hr />


      <p>
        Total duration:{" "}
        {itinerary.total_duration_minutes}
        {" minutes"}
      </p>


      <p>
        Total price: $
        {itinerary.total_price.toFixed(2)}
      </p>

    </div>
  );
}
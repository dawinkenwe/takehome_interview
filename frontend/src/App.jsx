import SearchForm from "./components/SearchForm";


function App() {

  function handleSearch(criteria) {
    console.log(
      "Searching:",
      criteria
    );
  }


  return (
    <div>
      <h1>
        SkyPath Flight Search
      </h1>

      <SearchForm
        onSearch={handleSearch}
      />
    </div>
  );
}


export default App;
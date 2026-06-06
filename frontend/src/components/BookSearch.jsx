import { useState } from "react";
import api from "../services/api";

function BookSearch({ onSelect }) {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);

  const searchBooks = async (value) => {
    setQuery(value);

    if (value.length < 2) {
      setResults([]);
      return;
    }

    try {
      const res = await api.get(
        `/books/search?query=${value}`
      );

      setResults(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div>
      <input
        type="text"
        placeholder="Search books..."
        value={query}
        onChange={(e) =>
          searchBooks(e.target.value)
        }
      />

      <div>
        {results.map((book) => (
          <div
            key={book.book_id}
            style={{
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
              padding: "10px",
              borderBottom: "1px solid #ddd",
            }}
          >
            <span>{book.title}</span>

            <div>
              <button
                onClick={() =>
                  onSelect(book, "like")
                }
              >
                👍 Like
              </button>

              <button
                onClick={() =>
                  onSelect(book, "dislike")
                }
                style={{
                  marginLeft: "8px",
                }}
              >
                👎 Dislike
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default BookSearch;
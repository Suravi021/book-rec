import { useState } from "react";

import BookSearch from "./components/BookSearch";
import SelectedBooks from "./components/SelectedBooks";
import RecommendationCard from "./components/RecommendationCard";

import api from "./services/api";

import "./App.css";

function App() {
  const [liked, setLiked] = useState([]);
  const [disliked, setDisliked] =
    useState([]);

  const [recommendations,
    setRecommendations] = useState([]);

  const addLiked = (book) => {
    if (
      liked.find(
        (b) =>
          b.book_id === book.book_id
      )
    )
      return;

    setLiked([...liked, book]);
  };

  const addDisliked = (book) => {
    if (
      disliked.find(
        (b) =>
          b.book_id === book.book_id
      )
    )
      return;

    setDisliked([
      ...disliked,
      book,
    ]);
  };

  const removeLiked = (id) => {
    setLiked(
      liked.filter(
        (b) => b.book_id !== id
      )
    );
  };

  const removeDisliked = (id) => {
    setDisliked(
      disliked.filter(
        (b) => b.book_id !== id
      )
    );
  };

  const getRecommendations =
    async () => {
      try {
        const res = await api.post(
          "/recommend",
          {
            liked: liked.map(
              (b) => b.title
            ),
            disliked:
              disliked.map(
                (b) => b.title
              ),
          }
        );

        setRecommendations(
          res.data
        );
      } catch (err) {
        console.error(err);
      }
    };

  return (
    <div className="container">
      <h1>
        Book Recommendation System
      </h1>

      <BookSearch
        onSelect={(book, action) => {
          if (action === "like") {
            addLiked(book);
          }

          if (action === "dislike") {
            addDisliked(book);
          }
        }}
      />

      <div className="lists">
        <SelectedBooks
          title="Liked Books"
          books={liked}
          removeBook={removeLiked}
        />

        <SelectedBooks
          title="Disliked Books"
          books={disliked}
          removeBook={
            removeDisliked
          }
        />
      </div>

      <button
        className="recommend-btn"
        onClick={
          getRecommendations
        }
      >
        Recommend Books
      </button>

      <div className="recommendations">
        {recommendations.map(
          (book) => (
            <RecommendationCard
              key={book.book_id}
              book={book}
            />
          )
        )}
      </div>
    </div>
  );
}

export default App;
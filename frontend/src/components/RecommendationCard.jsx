function RecommendationCard({ book }) {
  return (
    <div className="card">
      <h3>{book.title}</h3>

      <p>
        <strong>Author:</strong>{" "}
        {book.author}
      </p>

      <p>
        <strong>Rating:</strong>{" "}
        {book.average_rating}
      </p>

      <p>
        {book.description?.slice(
          0,
          200
        )}
        ...
      </p>
    </div>
  );
}

export default RecommendationCard;
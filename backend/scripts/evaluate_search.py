
from backend.app.db.database import SessionLocal

from backend.app.services.search_service import (
    rrf_search,
    rerank_candidates
)

from backend.app.services.evaluation_services import evaluate_method


# Relevance labels based on the five jobs in our database.
# These labels are manually assigned for this demonstration.
TEST_QUERIES = {
    "Python backend API development": {1},
    "building interactive web interfaces": {2},
    "AI predictive modeling": {3},
    "Java enterprise applications": {4},
    "data analysis and visualization": {5}
}

def evaluate_rrf(db, query, relevant_ids, k):
    return rrf_search(db, query, limit=k)


def evaluate_cross_encoder(db, query, relevant_ids, k):
    return rerank_candidates(query, rrf_search(db, query, limit=30))[:k]


SEARCH_METHODS = {"RRF": evaluate_rrf, "RRF + Cross-Encoder": evaluate_cross_encoder}


def main():
    db = SessionLocal()

    try:
        print("\nCAREERAI SEARCH EVALUATION")
        print("=" * 60)

        for method_name, search_function in SEARCH_METHODS.items():
            per_query = []
            for query, relevant_ids in TEST_QUERIES.items():
                results = search_function(db, query, relevant_ids, 3)
                from backend.app.services.evaluation_services import precision_at_k, ndcg_at_k
                per_query.append((precision_at_k(results, relevant_ids, 3), ndcg_at_k(results, relevant_ids, 3)))
            metrics = {"precision": sum(row[0] for row in per_query) / len(per_query),
                       "ndcg": sum(row[1] for row in per_query) / len(per_query)}

            print(f"\n{method_name} SEARCH")
            print("-" * 40)

            print(f"Precision@3: {metrics['precision']:.4f}")
            print(f"NDCG@3:      {metrics['ndcg']:.4f}")

        print("\nEvaluation completed.")

    finally:
        db.close()


if __name__ == "__main__":
    main()

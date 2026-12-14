import numpy as np

def multinomial_naive_bayes(X_train: np.ndarray, y_train: np.ndarray, X_test: np.ndarray, alpha: float = 1.0) -> np.ndarray:
    """
    Implements Multinomial Naive Bayes classifier.

    Args:
        X_train: Training count features (shape: N_train x D)
        y_train: Training labels (shape: N_train)
        X_test: Test count features (shape: N_test x D)
        alpha: Laplace smoothing parameter

    Returns:
        Predicted class labels for X_test (shape: N_test)
    """
    classes, counts = np.unique(y_train, return_counts=True)
    priors = counts/len(y_train)
    feature_prob = []
    for cls in classes:
        X_class = X_train[y_train==cls]
        feature_count = X_class.sum(axis=0)
        prob = (feature_count + alpha)/(feature_count.sum() + alpha*X_train.shape[1])
        feature_prob.append(prob)
    log_priors = np.log(priors)
    log_feature_prob = np.log(feature_prob)
    predictions =[]
    for sample in X_test:
        score = log_priors + np.sum(sample*log_feature_prob, axis=1)
        predicted_class = classes[np.argmax(score)]
        predictions.append(predicted_class)
    return np.array(predictions)

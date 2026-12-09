import numpy as np

def gaussian_naive_bayes(X_train: np.ndarray, y_train: np.ndarray, X_test: np.ndarray) -> np.ndarray:
    classes, counts = np.unique(y_train, return_counts=True)
    priors = counts/len(y_train)
    means = []
    variances = []
    for z in classes:
        X_class = X_train[y_train == z]
        m = np.mean(X_class, axis=0)
        var = np.var(X_class, axis=0)
        means.append(m)
        variances.append(var)
    means = np.array(means)
    variances = np.array(variances)
    def gaussian_pdf(x, mean, variance):
        exp = np.exp(-((x-mean)**2)/(2*variance))
        deno = np.sort(2*np.pi*variance)
        return exp / deno
    predictions = []
    for x in X_test:
        log_probabilities = []
        for i, z in enumerate(classes):
            log_prior = np.log(priors[i])
            likelihood = gaussian_pdf(x, means[i], variances[i])
            log_posterior = log_prior + np.sum(np.log(likelihood))
            log_probabilities.append(log_posterior)
        predicted_class = classes[np.argmax(log_probabilities)]
        predictions.append(predicted_class)
    return np.array(predictions)
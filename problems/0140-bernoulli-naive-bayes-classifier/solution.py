import numpy as np

class NaiveBayes():
    def __init__(self, smoothing=1.0):
        self.smoothing = smoothing

    def forward(self, X, y):
        self.classes = np.unique(y)
        
        self.priors = {}
        self.likelihoods = {}

        for c in self.classes:
            X_c = X[y==c]
            self.priors[c] = len(X_c)/len(y)
            count_c = np.sum(X_c, axis=0)
            self.likelihoods[c] = (count_c + self.smoothing)/(len(X_c) + 2*self.smoothing)

    def predict(self, X):
        predictions = []
        for x in X:
            scores = []
            for c in self.classes:
                log_prior = np.log(self.priors[c])
                p = self.likelihoods[c]
                log_likelihood = np.sum(x*np.log(p) + (1-x)*np.log(1-p))
                score = log_prior + log_likelihood
                scores.append(score)
            prediction = self.classes[np.argmax(scores)]
            predictions.append(prediction)
        return np.array(predictions)            
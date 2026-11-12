# scikit-learn: machine learning on the device. Trains a model that tells three kinds of iris
# flowers apart from four measurements (the classic iris data comes with scikit-learn, so this
# runs offline), checks it on flowers it has not seen, and names a new flower.
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

iris = load_iris()
names = list(iris.target_names)
print(f"{len(iris.data)} flowers, measured: {', '.join(iris.feature_names)}")

# Learn from three quarters of the flowers, test on the rest.
train_x, test_x, train_y, test_y = train_test_split(
    iris.data, iris.target, test_size=0.25, random_state=4, stratify=iris.target)
model = RandomForestClassifier(n_estimators=100, random_state=0).fit(train_x, train_y)
guesses = model.predict(test_x)
print(f"Right on {accuracy_score(test_y, guesses):.0%} of {len(test_y)} flowers it had not seen")

print("\nWhat it said (rows) for each real kind (columns):")
print(" " * 12 + "".join(f"{name:>12}" for name in names))
for name, row in zip(names, confusion_matrix(test_y, guesses).T):
    print(f"{name:>12}" + "".join(f"{count:>12}" for count in row))

print("\nWhat mattered most:")
for importance, feature in sorted(zip(model.feature_importances_, iris.feature_names), reverse=True):
    print(f"  {feature:<20} {importance:5.1%}")

# A new flower: sepal 6.2 x 2.9 cm, petal 4.8 x 1.6 cm, between two kinds.
flower = [[6.2, 2.9, 4.8, 1.6]]
chances = model.predict_proba(flower)[0]
best = chances.argmax()
print(f"\nA new flower is most likely {names[best]} ({chances[best]:.0%} sure)")

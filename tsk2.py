from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Features (input) and target (output)
X = df[['Hours']]
y = df['Score']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Display slope and intercept
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

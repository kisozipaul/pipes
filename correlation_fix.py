# Method 3: Correlation-based importance
print("\n=== CORRELATION-BASED FEATURE IMPORTANCE ===")

# Get features that exist in correlation matrix
corr_features = [col for col in X.columns if col in correlation_matrix.columns]
corr_values = [abs(correlation_matrix.loc['Leak', col]) for col in corr_features]

corr_importance = pd.DataFrame({
    'Feature': corr_features,
    'Abs_Correlation': corr_values
}).sort_values('Abs_Correlation', ascending=False)

print("Top 15 features by absolute correlation with target:")
print(corr_importance.head(15))

# Plot correlation importance
plt.figure(figsize=(12, 8))
sns.barplot(data=corr_importance.head(15), x='Abs_Correlation', y='Feature', palette='coolwarm')
plt.title('Top 15 Features - Absolute Correlation with Target', fontsize=14, fontweight='bold')
plt.xlabel('Absolute Correlation')
plt.tight_layout()
plt.show()
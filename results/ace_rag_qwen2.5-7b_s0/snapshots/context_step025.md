## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00006] helpful=0 harmful=0 :: Implement a conditional check within the lambda function used in `apply` method that ensures only entries with minutes exactly at the boundary are counted for their respective categories.
[str-00007] helpful=0 harmful=0 :: Always supplement the calculation of skewness and kurtosis with visual inspections such as histograms or Q-Q plots to more accurately assess normality.
[str-00008] helpful=0 harmful=0 :: Always use the correct parameters when calling pandas functions, such as `subset` for `dropna`, to avoid errors. Refer to official documentation or reliable sources for parameter usage.
[str-00009] helpful=0 harmful=0 :: Always validate column names using `df.columns` or similar methods before attempting to access them in a DataFrame. This ensures that the correct column is selected and prevents common typos from causing errors.
[str-00011] helpful=0 harmful=0 :: Always verify the order of values in the final answer, ensuring that the mean is provided first, followed by the standard deviation, as per the required format: @mean[mean_value] @standard_deviation[standard_deviation_value].
[str-00012] helpful=1 harmful=0 :: Before executing any code, create a step-by-step plan that includes checking the DataFrame's structure, verifying column names, and ensuring all necessary data preprocessing steps are completed. This will help maintain consistency and accuracy.
[str-00013] helpful=1 harmful=0 :: Always round p-values to the specified decimal places before printing them, ensuring that the output matches the required format.
[str-00015] helpful=1 harmful=0 :: Always display intermediate results in full precision before rounding, especially when dealing with floating-point arithmetic. This helps catch any discrepancies early and ensures the final output is accurate.
[str-00017] helpful=0 harmful=0 :: Ensure that boolean values are correctly formatted as `true` or `false`, not as strings like 'True' or 'False', when outputting results. This is crucial for maintaining consistency and accuracy in the final answer.
[str-00018] helpful=0 harmful=0 :: Always correctly interpret the p-value when performing hypothesis tests, such as t-tests. A p-value less than the significance level (0.05) indicates a statistically significant difference between groups.
[str-00019] helpful=0 harmful=1 :: Always interpret the p-value in conjunction with the correlation coefficient when determining the nature of the relationship between variables. If the p-value is greater than or equal to 0.05, report 'none' regardless of the correlation coefficient value.
[str-00020] helpful=0 harmful=0 :: Always consider both the correlation coefficient and p-value together when interpreting the results of a hypothesis test involving correlation. The correlation coefficient provides information about the strength and direction of the relationship, while the p-value indicates whether this relationship is statistically significant.
[str-00022] helpful=0 harmful=0 :: Always be mindful of floating-point arithmetic precision issues, especially when rounding. Ensure that the mean is calculated and rounded to two decimal places as specified.
[str-00023] helpful=0 harmful=0 :: Always ensure that column names are checked for any leading or trailing spaces before accessing them in a DataFrame. This step is crucial to avoid KeyErrors and ensures accurate data manipulation.
[str-00027] helpful=0 harmful=0 :: Always filter for non-null values in all relevant columns before calculating correlations. Use a single condition in the `dropna` method or boolean indexing to ensure that only rows with valid data are used.
[str-00029] helpful=0 harmful=0 :: Always validate the calculated Z-scores by visualizing their distribution using histograms or box plots. This helps ensure that values exceeding the threshold are correctly identified as outliers.

## FORMULAS & CALCULATIONS
[calc-00010] helpful=0 harmful=0 :: Calculate the mean 'FamilySize' for passengers who survived and those who did not survive using the following formula: `mean_family_size = df[df['Survived'] == 1]['FamilySize'].mean()`, then round to two decimal places. Repeat this process for passengers who did not survive.
[calc-00014] helpful=0 harmful=0 :: Calculate the skewness of the 'Fare' column using Pearson's moment coefficient of skewness, ensuring that you display the full precision value before rounding. Use the following formula: `skewness_value = df['Fare'].skew()`. Round this value to two decimal places only after verifying its exact value.
[calc-00016] helpful=0 harmful=0 :: Calculate the mean and standard deviation for both parties using full precision: `mean_democratic = df[df['Party'] == 'Democratic']['PercentageOfVotes'].mean()`, `std_dev_democratic = df[df['Party'] == 'Democratic']['PercentageOfVotes'].std(ddof=0)`. Repeat this process for the Republican party. Only round these values to 2 decimal places and 3 decimal places respectively at the final step.
[calc-00021] helpful=0 harmful=0 :: mean_dbh_cm = df['DBH_CM'].mean()
[calc-00024] helpful=0 harmful=0 :: abandonment_rate = (df[df['Timestamp'] == '20170413_080000']['Abandoned'].sum() / df[df['Timestamp'] == '20170413_080000']['TotalCalls'].sum()) * 100
[calc-00025] helpful=0 harmful=0 :: std_dev_compound = df['compound'].std(ddof=0)
[calc-00026] helpful=0 harmful=0 :: total_income = df['ApplicantIncome'] + df['CoapplicantIncome']
[calc-00028] helpful=0 harmful=0 :: Calculate the correlation coefficient for different star rating ranges using filtered data: 

```python
correlation_below_3 = df[(df['StarRating'] < 3) & (df['bubble_score'].notnull()) & (df['num_reviews'].notnull())]['bubble_score'].corr(df[(df['StarRating'] < 3) & (df['bubble_score'].notnull()) & (df['num_reviews'].notnull())]['num_reviews'], method='pearson')
correlation_3_to_4 = df[(df['StarRating'] >= 3) & (df['StarRating'] <= 4) & (df['bubble_score'].notnull()) & (df['num_reviews'].notnull())]['bubble_score'].corr(df[(df['StarRating'] >= 3) & (df['StarRating'] <= 4) & (df['bubble_score'].notnull()) & (df['num_reviews'].notnull())]['num_reviews'], method='pearson')
correlation_above_4 = df[df['StarRating'] > 4 & (df['bubble_score'].notnull()) & (df['num_reviews'].notnull())]['bubble_score'].corr(df[df['StarRating'] > 4 & (df['bubble_score'].notnull()) & (df['num_reviews'].notnull())]['num_reviews'], method='pearson')
```

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00001] helpful=0 harmful=0 :: Always check if the calculated R-squared value meets the threshold specified in the constraints. In this case, any value below 0.7 should be classified as a poor fit.
[err-00003] helpful=0 harmful=1 :: Failing to integrate missing value imputation into the data preprocessing pipeline can lead to inconsistent handling of missing values, resulting in incorrect model performance metrics.
[err-00004] helpful=0 harmful=0 :: Verifying the correctness of intermediate results can help catch any issues early on, ensuring that each step in the process is accurate.
[err-00005] helpful=0 harmful=0 :: Failing to apply a conditional check for exact minute boundaries can result in overcounting and incorrect category counts.
[err-00030] helpful=0 harmful=0 :: Avoid missing outlier detection due to incorrect Z-score interpretation by explicitly checking and validating each step of the calculation, including ensuring that all data points are accurately processed without errors.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
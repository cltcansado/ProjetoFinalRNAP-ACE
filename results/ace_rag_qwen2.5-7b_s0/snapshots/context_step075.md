## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00007] helpful=1 harmful=0 :: Always supplement the calculation of skewness and kurtosis with visual inspections such as histograms or Q-Q plots to more accurately assess normality.
[str-00012] helpful=1 harmful=0 :: Before executing any code, create a step-by-step plan that includes checking the DataFrame's structure, verifying column names, and ensuring all necessary data preprocessing steps are completed. This will help maintain consistency and accuracy.
[str-00013] helpful=1 harmful=0 :: Always round p-values to the specified decimal places before printing them, ensuring that the output matches the required format.
[str-00015] helpful=1 harmful=0 :: Always display intermediate results in full precision before rounding, especially when dealing with floating-point arithmetic. This helps catch any discrepancies early and ensures the final output is accurate.
[str-00020] helpful=0 harmful=0 :: Always consider both the correlation coefficient and p-value together when interpreting the results of a hypothesis test involving correlation. The correlation coefficient provides information about the strength and direction of the relationship, while the p-value indicates whether this relationship is statistically significant.
[str-00022] helpful=0 harmful=0 :: Always be mindful of floating-point arithmetic precision issues, especially when rounding. Ensure that the mean is calculated and rounded to two decimal places as specified.
[str-00023] helpful=0 harmful=0 :: Always ensure that column names are checked for any leading or trailing spaces before accessing them in a DataFrame. This step is crucial to avoid KeyErrors and ensures accurate data manipulation.
[str-00027] helpful=1 harmful=0 :: Always filter for non-null values in all relevant columns before calculating correlations. Use a single condition in the `dropna` method or boolean indexing to ensure that only rows with valid data are used.
[str-00029] helpful=1 harmful=0 :: Always validate the calculated Z-scores by visualizing their distribution using histograms or box plots. This helps ensure that values exceeding the threshold are correctly identified as outliers.
[str-00031] helpful=0 harmful=0 :: Always inspect the dataset's structure, including column names and data types, before proceeding with any machine learning tasks. Ensure that timestamps are converted to a proper datetime format using `pd.to_datetime()`.
[str-00032] helpful=2 harmful=0 :: Always handle missing values by imputing them appropriately, such as with the mean or median for numerical data and mode for categorical data. Use `df.fillna()` to apply these imputations.
[str-00033] helpful=0 harmful=0 :: Always convert string timestamps to datetime objects using `pd.to_datetime()`, ensuring that the correct format is specified, such as `%Y%m%d_%H%M%S` for the given timestamp.
[str-00035] helpful=0 harmful=0 :: Always validate the existence of specific columns using `if column_name in df.columns:` or similar checks. This ensures that the correct column is selected and prevents common typos from causing errors.
[str-00036] helpful=0 harmful=0 :: Always document the creation of new features by explicitly stating their names and purposes. For example, when adding a 'ratio' feature, clearly mention that this will be calculated as Balance / Limit to avoid confusion.
[str-00039] helpful=0 harmful=0 :: Always separate the calculation step from the rounding step when dealing with floating-point arithmetic. Use pandas functions to calculate statistics, then apply Python's built-in `round` function for final formatting.
[str-00040] helpful=0 harmful=0 :: Always verify the exact column name, including any spaces or punctuation, before accessing it in a DataFrame. This can be done by printing `df.columns` to check the exact names.
[str-00045] helpful=0 harmful=0 :: Always verify and print the exact values returned by statistical functions, such as the p-value from the t-test result. Use `round(p_value, 4)` to ensure the correct value is printed.
[str-00047] helpful=0 harmful=0 :: Always use library functions for statistical calculations to avoid precision issues. Libraries like pandas provide robust methods that handle edge cases and rounding errors effectively.
[str-00049] helpful=0 harmful=0 :: Focus on identifying the single most relevant feature for determining price categories based on the given boundaries. In this case, 'High' price alone should be recognized as the key feature.
[str-00053] helpful=0 harmful=0 :: Always validate and use the correct column name before performing any operations on a DataFrame. Ensure that the day of the week is correctly determined from the 'Date' column for calculating mean opening prices.
[str-00054] helpful=0 harmful=0 :: Always calculate the IQR to identify outliers in numerical columns. Use Q1 and Q3 to define the lower and upper bounds for outliers, then count the number of values that fall outside these bounds.
[str-00056] helpful=0 harmful=0 :: Always ensure that all strings, such as station names, are correctly formatted according to the required output format. Specifically, wrap station names in double quotes when printing.
[str-00057] helpful=0 harmful=0 :: Always consider both the p-value and the absolute value of r when interpreting the results of a hypothesis test involving correlation. A low p-value indicates statistical significance, while the magnitude of r (absolute value) determines the strength and linearity of the relationship.
[str-00058] helpful=0 harmful=0 :: Always ensure that the final answer is returned as a string in the exact format specified by the question. For example, if the question requires an answer in the form @country_with_highest_average_daily_vaccinations[country_name], directly output this formatted string without using print or any other method that might alter the formatting.
[str-00059] helpful=0 harmful=0 :: Always filter for non-null values in the SWX column before calculating mean and standard deviation. Use `df['SWX'].dropna()` to ensure that only rows with valid data are used.
[str-00060] helpful=0 harmful=0 :: Always exclude date columns from feature scaling using MinMaxScaler or similar methods to prevent errors. Ensure that only numeric data is processed for normalization.
[str-00063] helpful=0 harmful=0 :: Always use the correct column names when accessing DataFrame columns to prevent errors. For example, for TMAX observations, use 'TMAX_F' instead of 'TMAX'. Ensure that missing values are handled appropriately by either excluding them or filling them with appropriate values before performing calculations.
[str-00065] helpful=0 harmful=0 :: Always correctly encode categorical variables, where 'male' should be coded as 0 and 'female' as 1. Ensure the mean fare is rounded to four decimal places as specified in the constraints.
[str-00066] helpful=0 harmful=0 :: Always include a detailed reasoning trace that documents each step of the decision-making process, including how the Shapiro-Wilk test was applied, interpretation of the p-value, and conclusion about normality. This will provide insights into how the model arrived at its conclusions and allow for better understanding and validation of its outputs.
[str-00070] helpful=0 harmful=0 :: Always round both `mean_wage` and `std_wage` to two decimal places before formatting the final answer. This ensures that the values are presented in the correct format, matching the required output.
[str-00071] helpful=0 harmful=0 :: Always call the `mean_squared_error` function correctly by omitting any additional arguments such as `squared=False`. For RMSE, calculate it manually by taking the square root of the result: `rmse = np.sqrt(mean_squared_error(y_test, y_pred))`. This ensures accurate evaluation of model performance.
[str-00072] helpful=0 harmful=0 :: Always calculate model accuracy as a simple float value between 0 and 1, without any percentage symbol or rounding to three decimal places.
[str-00073] helpful=0 harmful=0 :: Always apply the `age_group` function directly after imputing the ages to ensure that all age values, including those imputed by the KNN algorithm, are properly classified into the appropriate 'Child', 'Teenager', 'Adult', and 'Senior' groups before performing any analysis or reporting.
[str-00074] helpful=0 harmful=0 :: Carefully interpret the correlation matrix, paying attention to both the magnitude and sign of the coefficients. Verify that the column names match exactly as they appear in the dataset.
[str-00075] helpful=0 harmful=0 :: Always define the bins for `pd.cut` functions correctly, ensuring that lower bounds are inclusive and upper bounds are exclusive (except for the last bin). Specifically, use `[0, percentile_25, percentile_75, np.inf]` to categorize 'Close' prices into 'High', 'Medium', and 'Low'.
[str-00077] helpful=0 harmful=0 :: Always use `df['Balance'].std(ddof=1)` to calculate the sample standard deviation when determining outliers using the Z-score method. This ensures accurate identification of data points that fall more than 3 standard deviations from the mean.
[str-00078] helpful=0 harmful=0 :: For countries with all life expectancy values missing, exclude those countries entirely from the imputation process. This can be done by filtering out these countries before performing the imputation step.
[str-00079] helpful=0 harmful=0 :: Always check if there are any non-zero valid entries before calculating a correlation coefficient and p-value. If no valid entries remain after cleaning, report that there is insufficient data for meaningful analysis.
[str-00081] helpful=0 harmful=0 :: Always round the mean value to one decimal place before printing it, using `'{:.1f}'.format(mean_wins)` or Python's built-in `round(mean_wins, 1)`. This ensures that the output matches the required format.
[str-00082] helpful=0 harmful=0 :: Always ensure that you round numerical results, such as mean temperatures, to the specified number of decimal places. Use Python's `round()` function with the correct number of decimal places to meet formatting requirements accurately.

## FORMULAS & CALCULATIONS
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
[calc-00034] helpful=0 harmful=0 :: Calculate the Z-score for each fare value in each passenger class and determine outliers based on a threshold of 3: `z_scores = df[(df['Pclass'] == pclass)]['Fare'].apply(lambda x: (x - df[(df['Pclass'] == pclass)]['Fare'].mean()) / df[(df['Pclass'] == pclass)]['Fare'].std(ddof=0))`. Then, count the number of outliers for each class using `outliers_count = z_scores[z_scores.abs() > 3].count()`.
[calc-00037] helpful=0 harmful=0 :: shapiro_wilk_p_value = stats.shapiro(df['RHO_OLD'])[1]
[calc-00038] helpful=0 harmful=0 :: correlation_limit_balance = df[['Limit', 'Balance']].dropna().corr().iloc[0, 1]
[calc-00042] helpful=0 harmful=0 :: Calculate the Pearson correlation coefficient (r) and its associated p-value for wind speed and atmospheric pressure when wind direction is equal to 180 degrees: `correlation_result = scipy.stats.pearsonr(df[df['DIR'] == 180]['WINDSPEED'], df[df['DIR'] == 180]['BARO'])`. The correlation coefficient (r) can be accessed using `correlation_result[0]` and the p-value using `correlation_result[1]`.
[calc-00043] helpful=0 harmful=0 :: z_scores_agri = (df['Agri'] - df['Agri'].mean()) / df['Agri'].std(ddof=0)
[calc-00044] helpful=0 harmful=0 :: outliers_count_agri = z_scores_agri[z_scores_agri.abs() > 3].count()
[calc-00046] helpful=0 harmful=0 :: mean_age = df['Age'].mean(skipna=True)
[calc-00048] helpful=0 harmful=0 :: mean_fare = df['Fare'].mean()
std_dev_fare = ((df['Fare'] - mean_fare)**2).sum() / len(df['Fare']) ** 0.5
[calc-00050] helpful=0 harmful=0 :: Create a histogram to visually inspect the distribution of BMI values: `plt.hist(df['BMI'], bins=20, edgecolor='black'); plt.title('Distribution of BMI Values'); plt.show()`
[calc-00051] helpful=0 harmful=0 :: Generate a Q-Q plot to assess the normality of the distribution: `stats.probplot(df['BMI'], plot=plt); plt.title('Q-Q Plot for BMI Values'); plt.show()`
[calc-00052] helpful=0 harmful=0 :: Calculate Z-scores for identifying outliers based on the population standard deviation formula: `z_scores = (df['Happiness Score'] - df['Happiness Score'].mean()) / df['Happiness Score'].std(ddof=0)`. Then, identify countries with Z scores outside the -3 to 3 range using `outliers = z_scores[z_scores.abs() > 3].index`.
[calc-00055] helpful=0 harmful=0 :: iqr_outliers_count = (df['obs_value'] < q1 - 1.5 * iqr) | (df['obs_value'] > q3 + 1.5 * iqr).sum()
[calc-00061] helpful=0 harmful=0 :: correlation_matrix = df[['MSFT', 'SPY', '.VIX']].dropna().corr()
[calc-00064] helpful=0 harmful=0 :: Calculate the median and range for TMAX_F and obs_value: 

```python
tmax_median = df[df['obs_type'] == 'TMAX']['TMAX_F'].median()
tmin_median = df[df['obs_type'] == 'TMIN']['TMAX_F'].median()
tmax_range = df[df['obs_type'] == 'TMAX']['TMAX_F'].max() - df[df['obs_type'] == 'TMAX']['TMAX_F'].min()
tmin_range = df[df['obs_type'] == 'TMIN']['TMAX_F'].max() - df[df['obs_type'] == 'TMIN']['TMAX_F'].min()
```
[calc-00067] helpful=0 harmful=0 :: Calculate the percentage of missing values in the 'Unnamed: 8' column using `isna().sum()` and divide by the total number of rows, then multiply by 100 to get the percentage. Round the result to two decimal places.
[calc-00068] helpful=0 harmful=0 :: Calculate the mean and standard deviation of the 'acceleration' column after removing outliers using the population standard deviation formula: `mean_acceleration = df[df['Z_score'].abs() <= 3]['acceleration'].mean()`, `std_dev_acceleration = df[df['Z_score'].abs() <= 3]['acceleration'].std(ddof=1)`. Round both values to two decimal places.
[calc-00069] helpful=0 harmful=0 :: mean_wage = df['wage'].mean()
[calc-00076] helpful=0 harmful=0 :: correlation_temp_humidity = df.dropna(subset=['temperature', 'humidity'])['temperature'].corr(df.dropna(subset=['temperature', 'humidity'])['humidity'], method='pearson')
[calc-00080] helpful=0 harmful=0 :: mean_wins = df['JAMES LOGAN'].dropna().astype(float).mean()
[calc-00083] helpful=0 harmful=0 :: missing_values_count = df[['HOMEDESCRIPTION', 'NEUTRALDESCRIPTION', 'VISITORDESCRIPTION', 'SCORE', 'SCOREMARGIN']].isna().sum()
[calc-00084] helpful=0 harmful=0 :: percentage_missing_values = (df['column_name'].isna().sum() / len(df)) * 100; round(percentage_missing_values, 2)

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00062] helpful=0 harmful=0 :: Failing to strictly adhere to the specified format for presenting the final answer can lead to errors, such as placing the standard deviation before the mean. Always double-check the order of values in the final output.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
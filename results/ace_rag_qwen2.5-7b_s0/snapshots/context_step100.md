## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00007] helpful=1 harmful=0 :: Always supplement the calculation of skewness and kurtosis with visual inspections such as histograms or Q-Q plots to more accurately assess normality.
[str-00012] helpful=1 harmful=0 :: Before executing any code, create a step-by-step plan that includes checking the DataFrame's structure, verifying column names, and ensuring all necessary data preprocessing steps are completed. This will help maintain consistency and accuracy.
[str-00013] helpful=1 harmful=0 :: Always round p-values to the specified decimal places before printing them, ensuring that the output matches the required format.
[str-00015] helpful=1 harmful=0 :: Always display intermediate results in full precision before rounding, especially when dealing with floating-point arithmetic. This helps catch any discrepancies early and ensures the final output is accurate.
[str-00027] helpful=1 harmful=0 :: Always filter for non-null values in all relevant columns before calculating correlations. Use a single condition in the `dropna` method or boolean indexing to ensure that only rows with valid data are used.
[str-00029] helpful=1 harmful=0 :: Always validate the calculated Z-scores by visualizing their distribution using histograms or box plots. This helps ensure that values exceeding the threshold are correctly identified as outliers.
[str-00032] helpful=2 harmful=0 :: Always handle missing values by imputing them appropriately, such as with the mean or median for numerical data and mode for categorical data. Use `df.fillna()` to apply these imputations.
[str-00045] helpful=0 harmful=0 :: Always verify and print the exact values returned by statistical functions, such as the p-value from the t-test result. Use `round(p_value, 4)` to ensure the correct value is printed.
[str-00047] helpful=0 harmful=0 :: Always use library functions for statistical calculations to avoid precision issues. Libraries like pandas provide robust methods that handle edge cases and rounding errors effectively.
[str-00049] helpful=0 harmful=0 :: Focus on identifying the single most relevant feature for determining price categories based on the given boundaries. In this case, 'High' price alone should be recognized as the key feature.
[str-00053] helpful=0 harmful=0 :: Always validate and use the correct column name before performing any operations on a DataFrame. Ensure that the day of the week is correctly determined from the 'Date' column for calculating mean opening prices.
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
[str-00086] helpful=0 harmful=0 :: Always ensure that floating-point arithmetic operations are handled consistently and precisely, especially when calculating standard deviations or other statistical measures. Use appropriate rounding techniques to match the required precision level.
[str-00087] helpful=0 harmful=0 :: Perform the Shapiro-Wilk test using scipy.stats.shapiro: `shapiro_wilk_p_value = stats.shapiro(df['Fare'])[1]`. Interpret the p-value: if p_value > 0.05, then the distribution is normal; otherwise, it is not.
[str-00088] helpful=0 harmful=0 :: Always check the actual column names in a dataset before performing any operations on them. Use `print(df.columns)` to list all available columns and ensure you are using the correct names.
[str-00089] helpful=0 harmful=0 :: Always document each step of the calculation process, including the rationale for choosing specific methods or thresholds. For example, when calculating correlations, explain why a certain threshold was used to filter non-null values and how this impacts the significance of the results.
[str-00090] helpful=0 harmful=0 :: Always include comments in your code to explain what each part is doing, especially when performing complex operations or using specific statistical methods. This will help maintain clarity and reduce errors.
[str-00091] helpful=0 harmful=0 :: Always create a mapping of expected statistical measures in the correct order before returning them, ensuring that the output matches the required format.
[str-00093] helpful=0 harmful=0 :: Always handle missing values by filtering out non-null values in the 'Age' column before performing the Shapiro-Wilk test. Use `df['Age'].dropna()` to ensure that only valid age data is used, which aligns with the constraints provided.
[str-00094] helpful=0 harmful=0 :: Always include all required library imports at the start of your scripts, such as `import numpy as np`, to avoid runtime errors. Ensure that all necessary functions are available in the current namespace.
[str-00095] helpful=0 harmful=0 :: Always round the mean value to the specified number of decimal places using the `round` function before printing or returning it. For example, use `mean_value_rounded = round(mean_percentage, 2)` and then format as a string if necessary: `'{:.2f}'.format(mean_value_rounded)`. This ensures that the final output is correctly rounded.
[str-00096] helpful=0 harmful=0 :: Always provide detailed comments or explanations within the code to clarify each step taken during the analysis. For example, explicitly mention that the correlation coefficient was calculated using Pearson's method and detailing how outliers were identified using z-scores.
[str-00097] helpful=0 harmful=0 :: Always round both mean and median values to two decimal places, even when using built-in functions like `median()`. Use the `round` function on these values before finalizing any output: `mean_value = round(df['Trips over the past 24-hours (midnight to 11:59pm)'].mean(), 2)` and `median_value = round(df['Trips over the past 24-hours (midnight to 11:59pm)'].median(), 2)`.
[str-00098] helpful=0 harmful=0 :: Always correctly interpret the p-value from the Shapiro-Wilk test: if the p-value is greater than 0.05, the distribution can be considered normal; otherwise, it is not.
[str-00099] helpful=0 harmful=0 :: Always round the p-value from statistical tests such as the Shapiro-Wilk test to the specified number of decimal places, even if the value is very close to zero. For example, use `round(shapiro_wilk_p_value, 4)` to ensure that the final output matches the required format.
[str-00100] helpful=0 harmful=0 :: Always ensure that the mean and standard deviation are formatted in the correct order: @mean_new[<value>] @std_dev_new[<value>]. Double-check this formatting before generating the final answer to prevent such mistakes.
[str-00101] helpful=0 harmful=0 :: Always interpret very small p-values, such as those close to zero, as being less than the significance level (0.05) when performing statistical tests like the Shapiro-Wilk test. This ensures that a value effectively equal to 0.0 is treated correctly in your analysis.
[str-00102] helpful=0 harmful=0 :: Always ensure that the chi-square statistic and p-value from statistical tests like `chi2_contingency` are printed using standard Python print statements. For example, use `print(chi_square_statistic)` and `print(p_value)`. This ensures visible output in the environment feedback.
[str-00103] helpful=0 harmful=0 :: Always wait for the full execution of a calculation, such as Pearson's correlation coefficient, before providing an answer. Ensure that all steps in the playbook are followed through to completion to avoid premature answers and ensure accuracy.
[str-00104] helpful=0 harmful=0 :: Always print out the DataFrame's columns using `print(df.columns)` to verify their exact spelling before accessing them in calculations. This helps catch typos or mismatches early on.
[str-00106] helpful=0 harmful=0 :: Always use pure Python's built-in functions (like `sum()` and `len()`) to calculate mean values, especially when specific constraints require avoiding the use of pandas or other libraries. This ensures strict adherence to given instructions.

## FORMULAS & CALCULATIONS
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
[calc-00105] helpful=0 harmful=0 :: Always verify and print the exact column names before performing any operations. Use `print(df.columns)` to ensure that you are using the correct columns, such as 'review_count' for calculating the mean number of reviews per hotel.

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00062] helpful=0 harmful=0 :: Failing to strictly adhere to the specified format for presenting the final answer can lead to errors, such as placing the standard deviation before the mean. Always double-check the order of values in the final output.
[err-00085] helpful=0 harmful=0 :: Always double-check the order of values when assigning them to their designated tags or variables. Ensure that @mean_gdp2007 is assigned the mean and @standard_deviation_gdp2007 is assigned the standard deviation before outputting the final answer.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
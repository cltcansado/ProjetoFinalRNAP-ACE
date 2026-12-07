## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00006] helpful=0 harmful=0 :: Implement a conditional check within the lambda function used in `apply` method that ensures only entries with minutes exactly at the boundary are counted for their respective categories.
[str-00007] helpful=0 harmful=0 :: Always supplement the calculation of skewness and kurtosis with visual inspections such as histograms or Q-Q plots to more accurately assess normality.
[str-00009] helpful=3 harmful=0 :: Always validate column names before performing operations that depend on them. Use df.columns to check all available column names in a DataFrame to avoid such issues.
[str-00011] helpful=0 harmful=0 :: Always ensure that the @mean value is presented first, followed by the @standard_deviation value when providing final answers. This can be enforced through a template or print statement format.
[str-00012] helpful=2 harmful=0 :: Always validate column names by printing out `df.columns` or checking them directly in the DataFrame to avoid typos and ensure accurate data manipulation.
[str-00015] helpful=0 harmful=0 :: Always validate the existence of required columns using `df.columns` and ensure that all data types are appropriate before performing statistical operations. This prevents errors such as attempting to calculate mean or standard deviation on non-numeric data.
[str-00017] helpful=0 harmful=0 :: Always ensure that when interpreting p-values, the significance level is correctly applied to determine if the null hypothesis can be rejected. This involves understanding that a p-value less than the chosen significance level (0.05) indicates a significant result.
[str-00020] helpful=0 harmful=0 :: Always verify and print out the column names in the DataFrame before running correlation tests or other statistical operations to ensure that all variable references match the actual data structure.
[str-00021] helpful=0 harmful=0 :: Always ensure that all operations are performed exactly as specified in the constraints, avoiding any additional checks or calculations unless explicitly required. This ensures accuracy and alignment with ground truth.
[str-00026] helpful=0 harmful=0 :: Always handle non-numeric values in numerical columns by cleaning or removing them before calculating Z-scores and identifying outliers. This ensures the data is consistent and suitable for statistical analysis.
[str-00028] helpful=0 harmful=0 :: Properly handle timestamps by converting them into a datetime format using `pd.to_datetime(df['Timestamp'])` before performing any operations that depend on time. This ensures accurate calculations and prevents errors.
[str-00029] helpful=0 harmful=0 :: Use actual data for features like 'num. calls answered' instead of relying on mean values, to ensure more accurate model training and predictions.
[str-00030] helpful=0 harmful=0 :: Always calculate Z-scores separately for each category or group when using methods like `groupby` followed by `transform`. This ensures that the resulting data structure is correctly handled and avoids index errors.
[str-00033] helpful=0 harmful=0 :: Always add newly calculated features back to the original DataFrame before returning or printing the result. This ensures that all necessary information is available for further analysis and maintains data integrity.
[str-00035] helpful=0 harmful=0 :: Include detailed comments and explanations within the code to document each step of the calculation. This will help in understanding the process, verifying intermediate results, and ensuring reproducibility.
[str-00036] helpful=0 harmful=0 :: Always convert all values in the 'avg. wait time' column to numeric before calculating Z-scores and identifying outliers. This ensures that any non-numeric or missing values are handled appropriately, preventing errors during statistical calculations.
[str-00038] helpful=0 harmful=0 :: Always strictly adhere to the specified conditions for classifying the type of relationship between variables based on their Pearson correlation coefficient (r) and p-value. Specifically, if the p-value is less than 0.05 and the absolute value of r is greater than or equal to 0.5, then it should classify the relationship as 'linear'. If the p-value is less than 0.05 and the absolute value of r is less than 0.5, then it should classify the relationship as 'nonlinear'. Otherwise, if the p-value is greater than or equal to 0.05, report that there is no significant correlation.
[str-00040] helpful=0 harmful=0 :: Always validate the loaded data by printing out the first few rows and checking for any unexpected values or inconsistencies. This ensures that the data is correctly read from the file before performing statistical tests.
[str-00043] helpful=0 harmful=0 :: Always ensure consistent and precise arithmetic operations during statistical calculations to avoid rounding errors. Use more precise data types (e.g., float64) for intermediate steps and round only at the final step.
[str-00045] helpful=0 harmful=0 :: Always create a new column in the DataFrame with the price categories based on given boundaries ('Low', 'Medium', 'High') before using it as the target variable for classification tasks.
[str-00046] helpful=0 harmful=0 :: Use appropriate methods for calculating feature importance in classification models, such as Gini impurity or mean decrease impurity, which are designed for categorical targets.
[str-00048] helpful=0 harmful=0 :: Always calculate Z-scores using the population standard deviation formula when identifying outliers. This ensures that the calculation is consistent and accurate, especially for small sample sizes.
[str-00050] helpful=0 harmful=0 :: Always use the same version of `scipy` as the ground truth environment or explicitly set all relevant parameters (e.g., equal_var) when performing statistical tests to maintain consistency.
[str-00052] helpful=0 harmful=0 :: Always directly print station names and numerical values as strings, avoiding the use of placeholders like `@`. For example, print: `most_missing_station_name['AGE00135039']` and `most_missing_station_count[0]`.
[str-00054] helpful=0 harmful=0 :: When formatting answers, ensure that string assignments strictly adhere to the specified format without including unnecessary Python syntax. For example: `@country_with_highest_average_daily_vaccinations['Gibraltar']`.

## FORMULAS & CALCULATIONS
[calc-00010] helpful=0 harmful=0 :: When calculating the mean 'FamilySize', ensure to round the result to two decimal places using `round(2)` before presenting the final answer.
[calc-00013] helpful=0 harmful=0 :: When conducting the Shapiro-Wilk Test and calculating p-values for normality checks, always round the p-values to four decimal places using `round(4)` before presenting the final answer.
[calc-00014] helpful=0 harmful=0 :: When calculating skewness, use `scipy.stats.skew(df['Fare'], nan_policy='omit')` to handle null values automatically and ensure the result is rounded to two decimal places using `round(2)` before presenting.
[calc-00018] helpful=0 harmful=0 :: When calculating means for different groups (e.g., 'Graduate' and 'Not Graduate'), ensure to use `df.groupby('Education')['LoanAmount'].mean()` to correctly aggregate the data.
[calc-00019] helpful=0 harmful=0 :: When calculating the p-value for Pearson correlation, use `scipy.stats.pearsonr(df['Difference in Votes'], df['Percentage Point Difference'])[1]` to obtain the exact p-value without rounding issues.
[calc-00022] helpful=0 harmful=0 :: When calculating call abandonment rates, use `abandonment_rate = (df[df['Timestamp'] == '20170413_080000']['Abandoned'].sum() / df[df['Timestamp'] == '20170413_080000']['Called'].sum()).round(2)` to ensure the rate is calculated based on available data and rounded to two decimal places.
[calc-00023] helpful=0 harmful=0 :: When calculating the mean and standard deviation of the 'compound' sentiment score column, ensure to use the exact tags '@compound_mean' for the mean value and '@compound_std' for the standard deviation in your final answer.
[calc-00024] helpful=0 harmful=0 :: Calculate the mean of 'TotalIncome' using `df['TotalIncome'].mean()` and round the result to two decimal places: `mean_total_income = df['TotalIncome'].mean().round(2)`. Calculate the standard deviation of 'TotalIncome' using `df['TotalIncome'].std()` and round the result to two decimal places: `std_total_income = df['TotalIncome'].std().round(2)`.
[calc-00025] helpful=0 harmful=0 :: When calculating correlations for different star rating ranges, use a dictionary or DataFrame to map each calculated correlation value back to its corresponding star rating range before reporting the final results. For example: `correlation_dict = {1: corr_val_1, 2: corr_val_2, ...}` and then report the values in the correct order.
[calc-00031] helpful=0 harmful=0 :: @shapiro_p_value = round(shapiro(df['Humidity'])[1], 4)
@distribution_type = 'Normal' if @shapiro_p_value > 0.05 else 'Non-Normal'
[calc-00032] helpful=0 harmful=0 :: @ratio = (df['Balance'] / df['Limit']).fillna(0)
[calc-00034] helpful=0 harmful=0 :: @mean_value = df['Value'].dropna().mean().round(2)
[calc-00037] helpful=0 harmful=0 :: @z_scores = (df['avg. wait time'] - df['avg. wait time'].mean()) / df['avg. wait time'].std()
[calc-00039] helpful=0 harmful=0 :: @outliers = df[df['Agri'].abs() > 3]['Agri']
[calc-00042] helpful=0 harmful=0 :: @mean_age = round(df['Age'].mean(), 2)
[calc-00044] helpful=0 harmful=1 :: @population_std_dev = ((df['Fare'] - df['Fare'].mean()) ** 2).sum() / len(df['Fare']) ** 0.5
[calc-00047] helpful=0 harmful=0 :: @skewness = round(scipy.stats.skew(df['bmi'], nan_policy='omit'), 2)
[calc-00049] helpful=0 harmful=0 :: @z_scores = (df['Happiness Score'] - df['Happiness Score'].mean()) / df['Happiness Score'].std(ddof=0)
[calc-00051] helpful=0 harmful=0 :: @iqr_lower_bound = df['obs_value'].quantile(0.25) - 1.5 * (df['obs_value'].quantile(0.75) - df['obs_value'].quantile(0.25))
@iqr_upper_bound = df['obs_value'].quantile(0.75) + 1.5 * (df['obs_value'].quantile(0.75) - df['obs_value'].quantile(0.25))
@outliers_count = len(df[(df['obs_value'] < @iqr_lower_bound) | (df['obs_value'] > @iqr_upper_bound)])
[calc-00053] helpful=0 harmful=0 :: @relationship_type = 'linear' if scipy.stats.pearsonr(df['wage'], df['exper'])[1] < 0.05 and abs(scipy.stats.pearsonr(df['wage'], df['exper'])[0]) >= 0.5 else ('nonlinear' if scipy.stats.pearsonr(df['wage'], df['exper'])[1] < 0.05 and abs(scipy.stats.pearsonr(df['wage'], df['exper'])[0]) < 0.5 else 'none')

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00001] helpful=0 harmful=0 :: Always check if the calculated R-squared value meets the threshold specified in the constraints. In this case, any value below 0.7 should be classified as a poor fit.
[err-00003] helpful=0 harmful=1 :: Failing to integrate missing value imputation into the data preprocessing pipeline can lead to inconsistent handling of missing values, resulting in incorrect model performance metrics.
[err-00004] helpful=0 harmful=0 :: Verifying the correctness of intermediate results can help catch any issues early on, ensuring that each step in the process is accurate.
[err-00005] helpful=0 harmful=0 :: Failing to apply a conditional check for exact minute boundaries can result in overcounting and incorrect category counts.
[err-00008] helpful=0 harmful=0 :: Avoid including invalid keyword arguments when calling pandas methods such as `dropna`. Ensure that the correct parameters are used without any additional or incorrect keywords. For example, use `df.dropna(subset=['row m/z'])` instead of `df.dropna(subaxis=1, subset=['row m/z'])`.
[err-00016] helpful=0 harmful=0 :: Avoid performing statistical calculations on columns with incorrect data types by first converting them using `pd.to_numeric` with appropriate error handling.
[err-00027] helpful=0 harmful=0 :: Avoid performing operations on non-numeric values in numerical columns by first converting or removing them to prevent errors such as TypeError during Z-score calculation.
[err-00041] helpful=0 harmful=0 :: Avoid loading data without validation, as this can lead to incorrect means and p-values in statistical tests. Always check the first few rows of the DataFrame after loading to ensure that the data is as expected.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
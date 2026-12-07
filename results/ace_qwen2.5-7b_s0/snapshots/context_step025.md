## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00006] helpful=0 harmful=0 :: Implement a conditional check within the lambda function used in `apply` method that ensures only entries with minutes exactly at the boundary are counted for their respective categories.
[str-00007] helpful=0 harmful=0 :: Always supplement the calculation of skewness and kurtosis with visual inspections such as histograms or Q-Q plots to more accurately assess normality.
[str-00009] helpful=3 harmful=0 :: Always validate column names before performing operations that depend on them. Use df.columns to check all available column names in a DataFrame to avoid such issues.
[str-00011] helpful=0 harmful=0 :: Always ensure that the @mean value is presented first, followed by the @standard_deviation value when providing final answers. This can be enforced through a template or print statement format.
[str-00012] helpful=0 harmful=0 :: Always validate column names by printing out `df.columns` or checking them directly in the DataFrame to avoid typos and ensure accurate data manipulation.
[str-00015] helpful=0 harmful=0 :: Always validate the existence of required columns using `df.columns` and ensure that all data types are appropriate before performing statistical operations. This prevents errors such as attempting to calculate mean or standard deviation on non-numeric data.
[str-00017] helpful=0 harmful=0 :: Always ensure that when interpreting p-values, the significance level is correctly applied to determine if the null hypothesis can be rejected. This involves understanding that a p-value less than the chosen significance level (0.05) indicates a significant result.
[str-00020] helpful=0 harmful=0 :: Always verify and print out the column names in the DataFrame before running correlation tests or other statistical operations to ensure that all variable references match the actual data structure.
[str-00021] helpful=0 harmful=0 :: Always ensure that all operations are performed exactly as specified in the constraints, avoiding any additional checks or calculations unless explicitly required. This ensures accuracy and alignment with ground truth.
[str-00026] helpful=0 harmful=0 :: Always handle non-numeric values in numerical columns by cleaning or removing them before calculating Z-scores and identifying outliers. This ensures the data is consistent and suitable for statistical analysis.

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

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00001] helpful=0 harmful=0 :: Always check if the calculated R-squared value meets the threshold specified in the constraints. In this case, any value below 0.7 should be classified as a poor fit.
[err-00003] helpful=0 harmful=1 :: Failing to integrate missing value imputation into the data preprocessing pipeline can lead to inconsistent handling of missing values, resulting in incorrect model performance metrics.
[err-00004] helpful=0 harmful=0 :: Verifying the correctness of intermediate results can help catch any issues early on, ensuring that each step in the process is accurate.
[err-00005] helpful=0 harmful=0 :: Failing to apply a conditional check for exact minute boundaries can result in overcounting and incorrect category counts.
[err-00008] helpful=0 harmful=0 :: Avoid including invalid keyword arguments when calling pandas methods such as `dropna`. Ensure that the correct parameters are used without any additional or incorrect keywords. For example, use `df.dropna(subset=['row m/z'])` instead of `df.dropna(subaxis=1, subset=['row m/z'])`.
[err-00016] helpful=0 harmful=0 :: Avoid performing statistical calculations on columns with incorrect data types by first converting them using `pd.to_numeric` with appropriate error handling.
[err-00027] helpful=0 harmful=0 :: Avoid performing operations on non-numeric values in numerical columns by first converting or removing them to prevent errors such as TypeError during Z-score calculation.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
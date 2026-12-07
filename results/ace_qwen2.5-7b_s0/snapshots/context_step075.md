## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00009] helpful=3 harmful=0 :: Always validate column names before performing operations that depend on them. Use df.columns to check all available column names in a DataFrame to avoid such issues.
[str-00012] helpful=7 harmful=0 :: Always validate column names by printing out `df.columns` or checking them directly in the DataFrame to avoid typos and ensure accurate data manipulation.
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
[str-00038] helpful=0 harmful=0 :: Always strictly adhere to the specified conditions for classifying the type of relationship between variables based on their Pearson correlation coefficient (r) and p-value. Specifically, if the p-value is less than 0.05 and the absolute value of r is greater than or equal to 0.5, then it should classify the relationship as 'linear'. If the p-value is less than 0.05 and the absolute value of r is less than 0.5, then it should classify the relationship as 'nonlinear'. Otherwise, if the p-value is greater than or equal to 0.05, report that there is no significant correlation.
[str-00040] helpful=0 harmful=0 :: Always validate the loaded data by printing out the first few rows and checking for any unexpected values or inconsistencies. This ensures that the data is correctly read from the file before performing statistical tests.
[str-00043] helpful=0 harmful=0 :: Always ensure consistent and precise arithmetic operations during statistical calculations to avoid rounding errors. Use more precise data types (e.g., float64) for intermediate steps and round only at the final step.
[str-00045] helpful=0 harmful=0 :: Always create a new column in the DataFrame with the price categories based on given boundaries ('Low', 'Medium', 'High') before using it as the target variable for classification tasks.
[str-00046] helpful=0 harmful=0 :: Use appropriate methods for calculating feature importance in classification models, such as Gini impurity or mean decrease impurity, which are designed for categorical targets.
[str-00048] helpful=0 harmful=0 :: Always calculate Z-scores using the population standard deviation formula when identifying outliers. This ensures that the calculation is consistent and accurate, especially for small sample sizes.
[str-00050] helpful=0 harmful=0 :: Always use the same version of `scipy` as the ground truth environment or explicitly set all relevant parameters (e.g., equal_var) when performing statistical tests to maintain consistency.
[str-00052] helpful=0 harmful=0 :: Always directly print station names and numerical values as strings, avoiding the use of placeholders like `@`. For example, print: `most_missing_station_name['AGE00135039']` and `most_missing_station_count[0]`.
[str-00054] helpful=0 harmful=0 :: When formatting answers, ensure that string assignments strictly adhere to the specified format without including unnecessary Python syntax. For example: `@country_with_highest_average_daily_vaccinations['Gibraltar']`.
[str-00056] helpful=0 harmful=0 :: Always ensure that when formatting outputs according to specific requirements, all elements are printed in the exact order as specified. For example, if the ground truth expects '@std_dev[1.50] @mean[4.61]', always print the standard deviation before the mean.
[str-00059] helpful=0 harmful=0 :: If the Shapiro-Wilk test rejects the null hypothesis, consider applying data transformations (e.g., log transformation) or using alternative tests like the Anderson-Darling test to further assess normality. This can help in dealing with non-normal distributions more effectively.
[str-00060] helpful=0 harmful=0 :: Always ensure that specific tags like `@missing_percentage` are used correctly and placed outside of print statements. This prevents syntax errors and ensures the environment feedback can properly evaluate the predicted answer.
[str-00061] helpful=0 harmful=0 :: Always ensure that when providing final answers, especially those involving numerical values like mean and standard deviation, the output strictly adheres to the required format. For example, if @mean_wage is followed by @std_wage in the ground truth, always present them in this exact order: @mean_wage[mean_value] @std_wage[std_value]. This can be enforced through a template or print statement format.
[str-00062] helpful=0 harmful=0 :: Always use the `mean_squared_error(y_true, y_pred)` function directly without the `squared` parameter and then take the square root to obtain the final RMSE value: `rmse = (mean_squared_error(y_test, y_pred)**0.5).round(4)`. This ensures accurate calculation of RMSE.
[str-00063] helpful=0 harmful=0 :: Always handle missing values in numerical columns by filling them with methods appropriate for the data type, such as median or mode, rather than using the mean. This ensures that the data is consistent and suitable for statistical analysis.
[str-00065] helpful=0 harmful=0 :: Always ensure that the data loaded into the DataFrame is accurate and correctly formatted before performing statistical tests. This includes checking for any unexpected values or inconsistencies in the first few rows of the DataFrame.
[str-00066] helpful=0 harmful=0 :: Ensure that the `age_group` function accurately categorizes ages within the specified ranges, including passengers aged between 12 and 18 as 'Teenagers'. This can be achieved by revisiting the logic of the `age_group` function and ensuring it correctly handles all age categories.
[str-00067] helpful=0 harmful=0 :: Always exclude non-numeric variables such as 'Country' from correlation calculations by filtering them out using `df.select_dtypes(include=[np.number])` before computing Pearson correlation coefficients.
[str-00068] helpful=0 harmful=0 :: Always validate that all values in numerical columns are numeric before performing any calculations, including percentiles and proportions. Use `pd.to_numeric` with error handling to ensure no non-numeric values remain.
[str-00069] helpful=0 harmful=0 :: Double-check the logic used in calculating counts and proportions by validating intermediate results, such as the distribution of categories before finalizing the count and proportion calculations.
[str-00070] helpful=0 harmful=0 :: Always ensure to handle missing values in both 'temperature' and 'humidity' columns by using the 'dropna' method before calculating the Pearson correlation coefficient. This prevents any discrepancies caused by incomplete data.
[str-00071] helpful=0 harmful=0 :: Always verify the initial answer with the actual output from code executions to ensure correct formatting and accuracy.
[str-00072] helpful=0 harmful=0 :: The model should explicitly print both the initial (`n_before`) and final (`n_after`) counts of missing values in the 'lifeExp' column. This would provide a clear trace of the preprocessing steps taken, making it easier to verify the correctness of the process.
[str-00073] helpful=0 harmful=0 :: Always validate and clean data column names to prevent issues like KeyError during data manipulation tasks. Use string methods such as `str.strip()` to ensure consistent naming conventions.
[str-00078] helpful=0 harmful=0 :: Always use `isnull().sum()` to efficiently identify columns with missing values. This method provides a quick overview of the number of missing entries in each column, allowing for targeted data cleaning and preprocessing.

## FORMULAS & CALCULATIONS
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
[calc-00047] helpful=0 harmful=0 :: @skewness = round(scipy.stats.skew(df['bmi'], nan_policy='omit'), 2)
[calc-00049] helpful=0 harmful=0 :: @z_scores = (df['Happiness Score'] - df['Happiness Score'].mean()) / df['Happiness Score'].std(ddof=0)
[calc-00051] helpful=0 harmful=0 :: @iqr_lower_bound = df['obs_value'].quantile(0.25) - 1.5 * (df['obs_value'].quantile(0.75) - df['obs_value'].quantile(0.25))
@iqr_upper_bound = df['obs_value'].quantile(0.75) + 1.5 * (df['obs_value'].quantile(0.75) - df['obs_value'].quantile(0.25))
@outliers_count = len(df[(df['obs_value'] < @iqr_lower_bound) | (df['obs_value'] > @iqr_upper_bound)])
[calc-00053] helpful=0 harmful=0 :: @relationship_type = 'linear' if scipy.stats.pearsonr(df['wage'], df['exper'])[1] < 0.05 and abs(scipy.stats.pearsonr(df['wage'], df['exper'])[0]) >= 0.5 else ('nonlinear' if scipy.stats.pearsonr(df['wage'], df['exper'])[1] < 0.05 and abs(scipy.stats.pearsonr(df['wage'], df['exper'])[0]) < 0.5 else 'none')
[calc-00055] helpful=0 harmful=0 :: @outlier_count = len(df[(df['SWX'] - df['SWX'].mean()).abs() > 3 * df['SWX'].std()])
@new_mean = round(df[df['SWX'].notna()]['SWX'].drop(outliers).mean(), 3)
@new_std_dev = round(df[df['SWX'].notna()]['SWX'].drop(outliers).std(), 3)
[calc-00057] helpful=0 harmful=0 :: @median_tmax = df[df['obs_type'] == 'TMAX']['TMAX_F'].median().round(2)
@range_tmax = df[df['obs_type'] == 'TMAX']['TMAX_F'].max() - df[df['obs_type'] == 'TMAX']['TMAX_F'].min()

@median_tmin = df[df['obs_type'] == 'TMIN']['obs_value'].median().round(2)
@range_tmin = df[df['obs_type'] == 'TMIN']['obs_value'].max() - df[df['obs_type'] == 'TMIN']['obs_value'].min()
[calc-00058] helpful=0 harmful=0 :: @correct_scaled_mean_fare = df['Fare'].apply(lambda x: (x - df['Fare'].min()) / (df['Fare'].max() - df['Fare'].min())).mean()
[calc-00064] helpful=0 harmful=0 :: @usflux_mean = df['USFLUX'].fillna(df['USFLUX'].median()).mean()
[calc-00074] helpful=0 harmful=0 :: @relationship_type = 'significant' if scipy.stats.pearsonr(df['event_hour'], df['EVENTMSGTYPE'])[1] < 0.05 else 'insignificant'
[calc-00075] helpful=0 harmful=0 :: @relationship_direction = 'positive' if scipy.stats.pearsonr(df['event_hour'], df['EVENTMSGTYPE'])[1] < 0.05 and abs(scipy.stats.pearsonr(df['event_hour'], df['EVENTMSGTYPE'])[0]) >= 0.5 else ('negative' if scipy.stats.pearsonr(df['event_hour'], df['EVENTMSGTYPE'])[1] < 0.05 and abs(scipy.stats.pearsonr(df['event_hour'], df['EVENTMSGTYPE'])[0]) <= -0.5 else 'none')
[calc-00076] helpful=0 harmful=0 :: @mean_wins = df['JAMES LOGAN'].dropna().astype(float).mean().round(1)
[calc-00077] helpful=0 harmful=0 :: @new_mean_neg = round(df[df['neg'].notna()]['neg'].drop(outliers).mean(), 2)
@new_std_dev_neg = round(df[df['neg'].notna()]['neg'].drop(outliers).std(), 2)

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00016] helpful=0 harmful=0 :: Avoid performing statistical calculations on columns with incorrect data types by first converting them using `pd.to_numeric` with appropriate error handling.
[err-00027] helpful=0 harmful=0 :: Avoid performing operations on non-numeric values in numerical columns by first converting or removing them to prevent errors such as TypeError during Z-score calculation.
[err-00041] helpful=0 harmful=0 :: Avoid loading data without validation, as this can lead to incorrect means and p-values in statistical tests. Always check the first few rows of the DataFrame after loading to ensure that the data is as expected.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
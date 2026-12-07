## STRATEGIES & INSIGHTS
[str-00002] helpful=1 harmful=0 :: Always apply missing value imputation before splitting the dataset. This ensures consistency in handling missing values across both training and testing sets, which is essential for accurate model evaluation.
[str-00009] helpful=3 harmful=0 :: Always validate column names before performing operations that depend on them. Use df.columns to check all available column names in a DataFrame to avoid such issues.
[str-00012] helpful=8 harmful=0 :: Always validate column names by printing out `df.columns` or checking them directly in the DataFrame to avoid typos and ensure accurate data manipulation.
[str-00028] helpful=0 harmful=0 :: Properly handle timestamps by converting them into a datetime format using `pd.to_datetime(df['Timestamp'])` before performing any operations that depend on time. This ensures accurate calculations and prevents errors.
[str-00029] helpful=0 harmful=0 :: Use actual data for features like 'num. calls answered' instead of relying on mean values, to ensure more accurate model training and predictions.
[str-00030] helpful=0 harmful=0 :: Always calculate Z-scores separately for each category or group when using methods like `groupby` followed by `transform`. This ensures that the resulting data structure is correctly handled and avoids index errors.
[str-00033] helpful=0 harmful=0 :: Always add newly calculated features back to the original DataFrame before returning or printing the result. This ensures that all necessary information is available for further analysis and maintains data integrity.
[str-00035] helpful=2 harmful=0 :: Include detailed comments and explanations within the code to document each step of the calculation. This will help in understanding the process, verifying intermediate results, and ensuring reproducibility.
[str-00040] helpful=0 harmful=0 :: Always validate the loaded data by printing out the first few rows and checking for any unexpected values or inconsistencies. This ensures that the data is correctly read from the file before performing statistical tests.
[str-00045] helpful=0 harmful=0 :: Always create a new column in the DataFrame with the price categories based on given boundaries ('Low', 'Medium', 'High') before using it as the target variable for classification tasks.
[str-00046] helpful=0 harmful=0 :: Use appropriate methods for calculating feature importance in classification models, such as Gini impurity or mean decrease impurity, which are designed for categorical targets.
[str-00048] helpful=0 harmful=0 :: Always calculate Z-scores using the population standard deviation formula when identifying outliers. This ensures that the calculation is consistent and accurate, especially for small sample sizes.
[str-00050] helpful=0 harmful=0 :: Always use the same version of `scipy` as the ground truth environment or explicitly set all relevant parameters (e.g., equal_var) when performing statistical tests to maintain consistency.
[str-00052] helpful=0 harmful=0 :: Always directly print station names and numerical values as strings, avoiding the use of placeholders like `@`. For example, print: `most_missing_station_name['AGE00135039']` and `most_missing_station_count[0]`.
[str-00054] helpful=0 harmful=0 :: When formatting answers, ensure that string assignments strictly adhere to the specified format without including unnecessary Python syntax. For example: `@country_with_highest_average_daily_vaccinations['Gibraltar']`.
[str-00056] helpful=0 harmful=0 :: Always ensure that when formatting outputs according to specific requirements, all elements are printed in the exact order as specified. For example, if the ground truth expects '@std_dev[1.50] @mean[4.61]', always print the standard deviation before the mean.
[str-00059] helpful=0 harmful=0 :: If the Shapiro-Wilk test rejects the null hypothesis, consider applying data transformations (e.g., log transformation) or using alternative tests like the Anderson-Darling test to further assess normality. This can help in dealing with non-normal distributions more effectively.
[str-00060] helpful=0 harmful=0 :: Always ensure that specific tags like `@missing_percentage` are used correctly and placed outside of print statements. This prevents syntax errors and ensures the environment feedback can properly evaluate the predicted answer.
[str-00063] helpful=1 harmful=1 :: Always handle missing values in numerical columns by filling them with methods appropriate for the data type, such as median or mode, rather than using the mean. This ensures that the data is consistent and suitable for statistical analysis.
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
[str-00079] helpful=0 harmful=0 :: Always double-check the filtering and grouping steps in your data processing pipeline. Ensure that only hotel brands with at least 10 hotels and a minimum of 100 reviews are included in the average star rating calculation to avoid incorrect results.
[str-00080] helpful=0 harmful=0 :: Always use `std(ddof=1)` when calculating the standard deviation on a subset of data, ensuring that the sample standard deviation is used as required by problem constraints.
[str-00082] helpful=0 harmful=0 :: Always interpret the p-value from statistical tests like the Shapiro-Wilk test by comparing it against the chosen significance level (0.05). If the p-value is not greater than 0.05, reject the null hypothesis and conclude that the data does not follow a normal distribution.
[str-00083] helpful=0 harmful=0 :: Always explicitly mention the column name when checking for outliers to provide additional clarity. For example, in the 'wind speed' column, use `z_scores = (df['wind speed'] - df['wind speed'].mean()) / df['wind speed'].std()` and print out the Z-scores or a summary of detected outliers.
[str-00085] helpful=0 harmful=0 :: Always calculate the Pearson correlation coefficient and p-value using `scipy.stats.pearsonr` to ensure accurate statistical significance testing.
[str-00088] helpful=0 harmful=0 :: Be aware that if the 'High' and 'Low' columns in a CSV file contain perfectly correlated data, the Pearson correlation coefficient will be exactly 1.0 (or -1.0 for inverse correlation), with no missing values to drop.
[str-00089] helpful=0 harmful=0 :: Always handle missing values in both features and target variables before splitting the dataset. Use `SimpleImputer` to impute missing values, ensuring that all necessary columns are present for both fitting and predicting.
[str-00090] helpful=0 harmful=0 :: Always use the correct mathematical operations for transformations and handle missing values appropriately before applying such transformations. Use precise data types (e.g., float64) for intermediate steps and round only at the final step to avoid rounding errors.
[str-00091] helpful=0 harmful=0 :: Always include any print statements or direct outputs from code executions in the final answer to ensure correctness.
[str-00092] helpful=0 harmful=0 :: Always correctly identify outliers by using `z_scores > 3` and `z_scores < -3`, which ensures that only values with a z-score strictly greater than 3 or less than -3 are considered outliers.
[str-00093] helpful=0 harmful=0 :: Always ensure that all formatting requirements specified in a problem are fully adhered to, even if they seem minor. For example, round both the mean and median values to two decimal places as explicitly stated in the question.
[str-00094] helpful=0 harmful=0 :: Always ensure that when calculating Mean Squared Error (MSE) for model evaluation, take the square root of the MSE value to obtain Root Mean Squared Error (RMSE): `rmse = (mean_squared_error(y_test, y_pred)**0.5).round(4)`.
[str-00095] helpful=0 harmful=0 :: Always extract and create new features like 'Title' from existing columns (e.g., 'Name') before performing any statistical tests or analyses. This ensures that all relevant data is included in the final model or test.
[str-00098] helpful=0 harmful=0 :: Ensure that the dataset is filtered correctly based on the specific criteria (model year) before calculating statistics.
[str-00099] helpful=0 harmful=0 :: Always verify and cross-check column names in a dataset before performing any calculations. This ensures accuracy and prevents errors due to incorrect data references.
[str-00100] helpful=0 harmful=0 :: Always ensure that when following constraints in a problem, each requirement is carefully read and interpreted to ensure compliance with all instructions. In this case, understanding that 'built-in Python' means using functions from numpy or pandas directly, not importing them as packages, would have led to the correct approach.

## FORMULAS & CALCULATIONS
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
[calc-00081] helpful=0 harmful=0 :: @mean_percentage = round(df[df['Year'].isin(non_outlier_years)]['Graduates'].mean(), 2)
@std_dev_percentage = round(df[df['Year'].isin(non_outlier_years)]['Graduates'].std(), 2)
[calc-00084] helpful=0 harmful=0 :: @pearson_corr, @p_value = scipy.stats.pearsonr(df['TOTUSJH'], df['TOTUSJZ'])
[calc-00086] helpful=0 harmful=0 :: @mean_fare = round(df[df['Pclass'] == class]['Fare'].mean(), 2)
@median_fare = df[df['Pclass'] == class]['Fare'].median()
@std_dev_fare = round(df[df['Pclass'] == class]['Fare'].std(ddof=0), 2)
[calc-00087] helpful=0 harmful=0 :: @mean_length = round(df['length'].mean(), 2)
[calc-00096] helpful=0 harmful=0 :: @pearson_corr, @p_value = scipy.stats.pearsonr(df['neg'], df['pos'])
@correlation_coefficient = round(@pearson_corr, 2)
[calc-00097] helpful=0 harmful=0 :: @model_year = df[df['horsepower'] == df['horsepower'].max()]['model year'].iloc[0]

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00027] helpful=0 harmful=0 :: Avoid performing operations on non-numeric values in numerical columns by first converting or removing them to prevent errors such as TypeError during Z-score calculation.
[err-00041] helpful=0 harmful=0 :: Avoid loading data without validation, as this can lead to incorrect means and p-values in statistical tests. Always check the first few rows of the DataFrame after loading to ensure that the data is as expected.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
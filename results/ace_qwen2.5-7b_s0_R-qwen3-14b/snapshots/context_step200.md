## STRATEGIES & INSIGHTS
[str-00003] helpful=4 harmful=0 :: Always verify the actual column names in the dataset before performing any analysis. Relying solely on the question's wording can lead to errors if the data's structure differs from expectations. Checking the dataset's schema is a critical step in data preprocessing.
[str-00009] helpful=12 harmful=0 :: Always double-check the exact column names before using them in code. This step is crucial to avoid errors such as KeyErrors and ensures that the correct data is being analyzed.
[str-00016] helpful=6 harmful=0 :: Always verify the data format (e.g., whether values are in percentages or decimals) before performing calculations. This ensures that the results are accurate and align with the actual data representation.
[str-00017] helpful=1 harmful=0 :: Always ensure that the calculated p-value is compared against the significance level (0.05) to accurately determine statistical significance. Incorrectly marking a correlation as significant when it is not can lead to false conclusions.
[str-00020] helpful=1 harmful=0 :: Always ensure that your final answer strictly adheres to the required format and matches the ground truth in terms of what is included or excluded. Even if additional information is correctly calculated, it should only be reported if explicitly required by the question or ground truth.
[str-00022] helpful=1 harmful=0 :: Always verify the presence of data in a filtered DataFrame by checking if any rows are present before performing calculations. Use `df.empty` to check for an empty DataFrame and handle cases where no data is available appropriately.
[str-00024] helpful=10 harmful=0 :: Before calculating correlations or other statistical measures, always convert non-numeric data in the relevant columns to numeric types using `pd.to_numeric()` with error handling (e.g., `errors='coerce'`). This ensures that only valid numerical values are used in calculations.
[str-00039] helpful=46 harmful=0 :: Always verify that the correct dataset is being used and that the data is properly loaded and filtered. This includes checking for missing or corrupted data, ensuring both groups have sufficient data points, and handling edge cases such as empty groups or identical values in the 'nsnps' column.
[str-00045] helpful=3 harmful=0 :: Always validate that the training and test sets are properly split to avoid data leakage, ensuring accurate performance metrics such as accuracy.
[str-00062] helpful=3 harmful=0 :: Always strictly adhere to the required answer format and exclude any tags or metrics not explicitly requested, even if they are correctly calculated. Ensure that all output matches the specified format exactly.
[str-00073] helpful=1 harmful=0 :: Always ensure that the dataset used for analysis matches the expected data by cross-verifying intermediate results against ground truth values. This step helps catch any discrepancies early and ensures accurate correlation calculations.
[str-00078] helpful=13 harmful=0 :: Always verify the presence of the required columns in the dataset before performing any calculations. Use `df.columns` to check for the existence of necessary columns, ensuring that no errors occur due to missing data.
[str-00086] helpful=5 harmful=0 :: Always use the exact same dataset for both the execution of the code and the ground truth calculation to avoid discrepancies in statistical measures such as mean, median, and standard deviation.
[str-00091] helpful=3 harmful=0 :: Always ensure that all required libraries are imported at the beginning of the script. When using functions like `np.log`, it is essential to import `numpy` as `np` to avoid runtime errors. This is a best practice in Python data science workflows.
[str-00126] helpful=9 harmful=0 :: Always ensure that the correct dataset is being used and that it contains all required columns. Verify column names using `df.columns` before performing any calculations to avoid errors such as KeyErrors.
[str-00129] helpful=3 harmful=0 :: Always handle missing values by checking for their presence in critical columns before performing any calculations. For instance, if the 'diff_range' feature is to be generated from 'min_diffsel' and 'max_diffsel', ensure that both these columns have no missing values or use appropriate imputation techniques like mean imputation.
[str-00148] helpful=1 harmful=0 :: Before training the model, ensure that there are rows remaining in the filtered DataFrame after handling missing values. Use `len(df)` to check the number of rows and ensure that at least one row is present.
[str-00165] helpful=1 harmful=0 :: Always create new features by combining or transforming existing columns as needed. For example, to calculate the 'Price Range', subtract 'Low Price' from 'High Price'. Ensure that any new feature is calculated using appropriate pandas functions and handle missing values appropriately before performing further calculations.
[str-00184] helpful=2 harmful=0 :: Always ensure that the output format matches the ground truth exactly, including formatting conventions for identifiers and rounding rules for numerical values. Pay close attention to the data's structure and the required output format to avoid misinterpretation.
[str-00190] helpful=0 harmful=0 :: When performing a two-sample Kolmogorov-Smirnov test, ensure that both samples have sufficient data points. Use `df['Age'].count()` to check the number of valid age values in each group before proceeding with the test.
[str-00191] helpful=0 harmful=0 :: Always verify that the Min-Max normalization process is applied to the correct 'Income' and 'Balance' columns. Use `df.columns` to check for the existence of necessary columns, ensuring that no errors occur due to missing data.
[str-00193] helpful=0 harmful=0 :: Always verify the actual values in the 'indicator_of_free_agency_eligibility' column before performing any grouping operations. Ensure that the labels used (e.g., 0 and 1) match the expected categories ('eligible' and 'not eligible') to avoid misinterpretation.
[str-00195] helpful=0 harmful=0 :: Always use standard Python string formatting methods, such as `f-strings`, to produce the required output format. This ensures that the code runs without errors and adheres to valid syntax.
[str-00196] helpful=0 harmful=0 :: Always verify the data integrity and consistency with environment feedback. Ensure that the correct dataset is being used by cross-verifying intermediate results against ground truth values, and adjust answers based on any discrepancies.
[str-00199] helpful=0 harmful=0 :: When working with time series data, always ensure that the 'Close' price column is properly indexed by date to accurately calculate daily returns. Use `df.set_index('Date', inplace=True)` to set the index and then use `df['Daily Return'] = df['Close'].pct_change() * 100` to create the new 'Daily Return' column.
[str-00203] helpful=0 harmful=0 :: Always verify the presence of the 'WINDSPEED' column in the dataset before performing the Shapiro-Wilk test. Use `if 'WINDSPEED' in df.columns:` to check for its existence, and handle cases where it is missing by setting default values or skipping the test.
[str-00205] helpful=0 harmful=0 :: Always ensure that the model uses a statistical method that provides p-values for each predictor, such as using the `statsmodels` library instead of `sklearn.linear_model.LinearRegression`, which does not provide p-values. The correct approach would be to fit the model with `statsmodels` and then extract the p-values from the summary output to determine significance.
[str-00206] helpful=0 harmful=0 :: Always verify the data types of columns before performing numerical operations like mean, median, or standard deviation. Use `df.dtypes` to inspect column types and ensure that only numeric columns are used for such calculations.
[str-00210] helpful=0 harmful=0 :: Always ensure that the final answer strictly adheres to the required format, including proper use of commas, brackets, and quotation marks. Pay close attention to the exact syntax specified in the problem statement to avoid formatting-related errors.
[str-00212] helpful=0 harmful=0 :: Always verify that the 'Close' column contains at least one unique value before performing statistical calculations. Use `df['Close'].nunique()` to check for uniqueness and handle cases where all values are identical or missing by providing a default result.
[str-00216] helpful=0 harmful=0 :: Always ensure that the correct set of features is used for model training and evaluation. Feature selection is a critical step in building predictive models, and using an incomplete or incorrect set of features can lead to poor model performance. It is important to align the feature sets with the problem's requirements and the data's structure.
[str-00217] helpful=0 harmful=0 :: Always handle potential edge cases by checking for missing or non-numeric values in critical columns before performing correlation analysis. Use `pd.to_numeric()` with error handling (e.g., `errors='coerce'`) to convert non-numeric data and drop rows with missing values using `df.dropna(subset=['age', 'fare', 'SibSp', 'Parch'])`.

## FORMULAS & CALCULATIONS
[calc-00188] helpful=0 harmful=0 :: To ensure that the correct country with the highest average number of cases in the 'Americas' region is selected, explicitly calculate and print the average number of cases for each country before determining the final answer. This step helps catch any discrepancies early and ensures accurate selection.
[calc-00189] helpful=0 harmful=0 :: To apply Kernel Density Estimation (KDE) for age distribution: 1. Filter the data to include only male and female passengers who did not survive; 2. Use `df['Age'].plot.kde()` or `sns.kdeplot(df[df['Survived'] == 0]['Age'], hue=df[df['Survived'] == 0]['Sex'])` to visualize the KDE for each group.
[calc-00192] helpful=0 harmful=0 :: To correctly apply Min-Max normalization to 'Income' and 'Balance':
1. Verify the column names: `if 'Income' in df.columns and 'Balance' in df.columns:`.
2. Impute missing values if any: `df['Education'] = df['Education'].fillna(df['Education'].mode()[0])`.
3. Apply Min-Max normalization: 
```python
from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()
df[['Income', 'Balance']] = scaler.fit_transform(df[['Income', 'Balance']])```
4. Ensure no missing values in the normalized columns before further processing.
[calc-00194] helpful=0 harmful=0 :: To correctly group by the 'indicator_of_free_agency_eligibility' column, use `df.groupby('indicator_of_free_agency_eligibility')['number_of_runs'].mean()` to calculate the mean number of runs for each eligibility category.
[calc-00197] helpful=0 harmful=0 :: To correctly extract the coefficients and p-values from a fitted regression model using `statsmodels`, use the following method: 
1. Fit the model: `model = smf.ols('Fare ~ Age + Pclass', data=df).fit()`.
2. Extract the coefficients and p-values: `coefficients = model.params; p_values = model.pvalues`. Ensure that these are accessed using the correct labels (e.g., column names of the design matrix) to avoid errors.
[calc-00198] helpful=0 harmful=0 :: Before performing the one-way ANOVA, ensure that each year has at least a minimum number of observations (e.g., 5) to avoid running the test on insufficient data. Use `df[df['Year'] == year]['Damage'].count()` to check the count for each year and skip the ANOVA if any year has fewer than the required number of observations.
[calc-00200] helpful=0 harmful=0 :: To calculate the mean and standard deviation of the 'Daily Return' column, use `mean_daily_return = df['Daily Return'].mean().round(2)` and `std_dev_daily_return = df['Daily Return'].std().round(2)`. This ensures that the results are rounded to two decimal places as required.
[calc-00201] helpful=0 harmful=0 :: To calculate the median age of male passengers who survived and paid a fare greater than the average fare, follow these steps: 1. Filter the DataFrame based on the conditions: `df = df[(df['Sex'] == 'male') & (df['Survived'] == 1) & (df['Fare'] > df['Fare'].mean())]`. 2. Drop rows with null values in the 'Age' column: `df = df.dropna(subset=['Age'])`. 3. Calculate the median age: `median_age = df['Age'].median()`. 4. Round the result to two decimal places: `rounded_median_age = round(median_age, 2)`. This ensures that only relevant data is used in the calculation and handles missing values appropriately.
[calc-00202] helpful=0 harmful=0 :: Before calculating the Pearson correlation coefficient, always ensure that both 'votes_dem' and 'votes_gop' columns contain valid numeric values. Use `pd.to_numeric(df['votes_dem'], errors='coerce')` and `pd.to_numeric(df['votes_gop'], errors='coerce')` to convert non-numeric data to NaNs and then drop rows with missing values using `df.dropna(subset=['votes_dem', 'votes_gop'])`. This ensures that only valid numeric data is used in the correlation calculation.
[calc-00204] helpful=0 harmful=0 :: To perform the Shapiro-Wilk test on 'WINDSPEED' while handling missing columns: 1. Verify column presence: `if 'WINDSPEED' in df.columns:`. 2. Run the test only if the column is present: `shapiro_test_result = scipy.stats.shapiro(df['WINDSPEED'])` if 'WINDSPEED' in df.columns else None; p_value = shapiro_test_result.pvalue if shapiro_test_result else None.
[calc-00207] helpful=0 harmful=0 :: To create and analyze the 'batting_average_minus_on_base_percentage' feature: 1. Calculate the new feature as `df['batting_average_minus_on_base_percentage'] = df['batting_average'] - df['on_base_percentage']`. 2. Drop rows with null values in both columns using `df.dropna(subset=['batting_average', 'on_base_percentage'])`. 3. Compute the mean and standard deviation of this new feature: `mean_value = df['batting_average_minus_on_base_percentage'].mean()`, `std_deviation = df['batting_average_minus_on_base_percentage'].std()`.
[calc-00208] helpful=0 harmful=0 :: Before standardizing the 'AveOccup' column, handle any missing values in the 'MedInc' column by imputing them with the mean value: `df['MedInc'] = df['MedInc'].fillna(df['MedInc'].mean())`. This ensures that no errors occur during the standardization process.
[calc-00209] helpful=0 harmful=0 :: To filter the data for 1st and 3rd class passengers, use: df = df[df['Pclass'].isin([1, 3])]. This ensures that only relevant rows are included in the analysis. To handle null values in the 'Age' column before applying statistical tests, drop these rows using: df = df.dropna(subset=['Age']).
[calc-00211] helpful=0 harmful=0 :: To identify outliers using the IQR method: 
1. Calculate the first quartile (Q1) and third quartile (Q3) of the 'Fare' column using `np.percentile(df['Fare'], [25, 75])`. 
2. Compute the interquartile range (IQR) as `iqr = q3 - q1`. 
3. Define the lower and upper bounds for outliers as `lower_bound = q1 - 1.5 * iqr` and `upper_bound = q3 + 1.5 * iqr`. 
4. Identify outliers by filtering rows where 'Fare' is outside these bounds: `outliers = df[(df['Fare'] < lower_bound) | (df['Fare'] > upper_bound)]`. 
5. Count the number of outliers and determine their range using `len(outliers)` for count and `outliers['Fare'].min(), outliers['Fare'].max()` for the range.
[calc-00213] helpful=0 harmful=0 :: To calculate the mean fare paid by passengers, use: `mean_fare = df['Fare'].mean()`. Then round off the result to two decimal places using `rounded_mean_fare = round(mean_fare, 2)`. This ensures that the calculation is done efficiently and adheres to the required formatting.
[calc-00214] helpful=0 harmful=0 :: To correctly calculate the mean of the 'STEM' feature for the years beyond 2000, including the year 2000: 
1. Filter the DataFrame to include only the relevant years and ensure that the 'Year' column is numeric using `df['Year'] = pd.to_numeric(df['Year'], errors='coerce')`. 
2. Sum the percentages of graduates in the fields of Computer Science, Engineering, Math and Statistics, and Physical Sciences: `stem_feature = df[['ComputerScience', 'Engineering', 'MathAndStatistics', 'PhysicalSciences']].sum(axis=1)`. 
3. Calculate the mean of the 'STEM' feature using `mean_stem = stem_feature.mean()`. Ensure that missing values are handled appropriately by checking for NaNs and excluding them from the calculation: `mean_stem = stem_feature.dropna().mean()` if there are any missing values.

## CODE SNIPPETS & TEMPLATES
[code-00215] helpful=0 harmful=0 :: Handle missing values before training the logistic regression model:
```python
# Check for missing values in critical columns
critical_columns = ['Age', 'Sex', 'Fare']
for column in critical_columns:
    if df[column].isnull().sum() > 0:
        # Impute missing values with median or mean as appropriate
        df[column] = df[column].fillna(df[column].median())
```
Ensure that the model is retrained after handling missing values.

## COMMON MISTAKES TO AVOID

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS
Supporting files for the mass balance report
=============================================

Open ../mass_balance_report.html for the results. These files are for anyone
who wants the numbers behind it, in Excel or in their own tools.

results.json                      Everything in the report, machine-readable (format: references/output_format.md in the skill)
mass_balance_report.md            The report as Markdown
chart_closure.png                 Each balance over time, with incidents shaded
chart_detection.png               The detection statistic against its alarm threshold
chart_volume_vs_mass.png          Volume against mass basis (only when volumetric meters are involved)
constraint_residuals_hourly.csv   Each balance's residual, hourly
measured_variables_hourly.csv     Every measured value used in the balance, hourly
stream_mass_flows_daily.csv       Each stream in kg/h, daily averages
detection.csv                     Hourly detection statistics

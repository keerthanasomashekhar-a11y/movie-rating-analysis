@echo off
REM Change this path to your Java 11 installation
SET JAVA_HOME=C:\Java\jdk-11
SET PATH=%JAVA_HOME%\bin;%PATH%

REM Change this path to your Spark installation
SET SPARK_HOME=C:\apachespark
SET PATH=%SPARK_HOME%\bin;%PATH%

echo Using Java from: %JAVA_HOME%
java -version

REM Start Spark shell
spark-shell

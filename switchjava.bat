@echo off
REM =====================================================
REM Switch Java version quickly (works CMD & PowerShell)
REM Usage: switchjava 11  OR  switchjava 17
REM =====================================================

REM Define your Java installation paths
set "JAVA_11_HOME=C:\Program Files\Eclipse Adoptium\jdk-11.0.29.7-hotspot"
set "JAVA_17_HOME=C:\Program Files\Eclipse Adoptium\jdk-17.0.17.10-hotspot"

REM Check the argument
if "%1"=="11" (
    setx JAVA_HOME "%JAVA_11_HOME%"
    REM Prepend Java 11 bin to PATH
    setx PATH "%JAVA_11_HOME%\bin;%PATH%"
    echo Switched to Java 11
) else if "%1"=="17" (
    setx JAVA_HOME "%JAVA_17_HOME%"
    REM Prepend Java 17 bin to PATH
    setx PATH "%JAVA_17_HOME%\bin;%PATH%"
    echo Switched to Java 17
) else (
    echo Usage: switchjava 11 OR switchjava 17
)

REM Display the currently active java version
java -version

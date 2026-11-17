# LIS4369 - A5: Learn to Use R (tutorial commands)
# Developer: Wyatt Campbell
# Tutorial: "Learn to Use R: Your hands-on guide" (Sharon Machlis)

# ---------- Getting started ----------
# getwd()                     # current working directory
# setwd("C:/path/to/folder")  # change working directory
?mean                         # help on a function
example(mean)                 # run examples for a function

# ---------- Variables and vectors ----------
x <- 3                        # assignment operator
x
y <- c(5, 3, 8, 10)           # c() combines values into a vector
y
mean(y)
median(y)
max(y)
min(y)
length(y)
rm(x)                         # remove variable

# ---------- Install / load packages ----------
# install.packages("dplyr")    # run ONCE, then comment out
# install.packages("ggplot2")  # run ONCE, then comment out
library(dplyr)
library(ggplot2)

# ---------- Built-in data: mtcars ----------
data(mtcars)
head(mtcars)                  # first 6 rows
tail(mtcars)                  # last 6 rows
str(mtcars)                   # structure of data frame
summary(mtcars)               # summary statistics
colnames(mtcars)              # column names
nrow(mtcars)
ncol(mtcars)
dim(mtcars)

# ---------- Analyze a column ----------
mean(mtcars$mpg)
median(mtcars$mpg)
max(mtcars$mpg)
min(mtcars$mpg)
sd(mtcars$mpg)
table(mtcars$cyl)             # count cars by number of cylinders

# ---------- Subsetting ----------
mtcars[mtcars$mpg > 20, ]                       # rows where mpg > 20
mtcars[mtcars$mpg > 20, c("mpg", "hp")]         # only mpg and hp columns
mtcars[mtcars$mpg == max(mtcars$mpg), ]         # car with highest mpg
subset(mtcars, mpg > 20, c("mpg", "hp"))        # same, using subset()
mpg20 <- mtcars$mpg > 20
mtcars[mpg20, ]

# ---------- dplyr ----------
filter(mtcars, mpg > 20)
select(mtcars, mpg, hp)
filter(mtcars, mpg > 20) %>% select(mpg, hp)
mtcars %>%
  filter(mpg > 20) %>%
  select(mpg, hp) %>%
  arrange(desc(mpg))

# ---------- Base R plots ----------
plot(mtcars$disp, mtcars$mpg)
plot(mtcars$disp, mtcars$mpg,
     xlab = "Engine displacement",
     ylab = "mpg",
     main = "MPG compared with engine displacement")
hist(mtcars$mpg)
hist(mtcars$mpg, breaks = 10, col = "lightblue",
     main = "Histogram of MPG", xlab = "Miles per gallon")
boxplot(mtcars$mpg, main = "MPG")
boxplot(mpg ~ cyl, data = mtcars,
        xlab = "Cylinders", ylab = "MPG",
        main = "MPG by number of cylinders")

cylcount <- table(mtcars$cyl)
barplot(cylcount)
barplot(cylcount, main = "Cars by number of cylinders",
        xlab = "Cylinders", ylab = "Count")

# ---------- Bar chart: test scores ----------
testscores <- c(96, 71, 85, 92, 82, 78, 72, 81, 68, 61, 78, 86, 90)
barplot(testscores)
barplot(sort(testscores, decreasing = TRUE))
mycolors <- c("red", "blue")
barplot(sort(testscores, decreasing = TRUE), col = mycolors)
testcolors <- ifelse(testscores >= 80, "blue", "red")
barplot(sort(testscores, decreasing = TRUE),
        col = testcolors[order(testscores, decreasing = TRUE)],
        main = "Test scores descending")

# ---------- ggplot2 ----------
ggplot(mtcars, aes(x = disp, y = mpg)) +
  geom_point() +
  labs(title = "MPG vs. engine displacement")

ggplot(mtcars, aes(x = factor(cyl), fill = factor(cyl))) +
  geom_bar()

# ---------- Stock data (optional; requires quantmod + internet) ----------
# install.packages("quantmod")
# library(quantmod)
# getSymbols("AAPL")
# barChart(AAPL)
# barChart(AAPL, subset = "last 14 days")
# chartSeries(AAPL, subset = "last 14 days")
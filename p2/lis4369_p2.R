# LIS4369 - Project 2: lis4369_p2.R
# Developer: Wyatt Campbell

# Clear RStudio console, environment, plot panes and free up memory at once:
rm(list = ls(envir = globalenv()), envir = globalenv()); if(!is.null(dev.list())) dev.off(); gc(); cat("\014")

# set working directory (YOUR p2 folder):
setwd('C:/Program Files/Ampps/www/lis4369/p2/')

library(ggplot2)

# Read Motor Trend Car Road Tests data into variable "mtcars":
url = "http://vincentarelbundock.github.io/Rdatasets/csv/datasets/mtcars.csv"
mtcars <- read.csv(file=url,head=TRUE,sep=",")
View(mtcars, "Motor Trend Car Data") # opens data in RStudio viewer tab

# contingency table: engine shape (vs) by number of gears (stored for later use)
counts <- table(mtcars$vs, mtcars$gear)

# Divert all subsequent output from console to external file:
sink("lis4369_p2_output.txt")

cat("*** Report/Command Requirements ***\n")
cat("1) Display all data from file:\n")
mtcars

cat("\n", "2) Display 1st 10 records:\n")
head(mtcars, 10)

cat("\n", "3) Display last 10 records:\n")
tail(mtcars, 10)

cat("\n", "4) Compactly display internal structure of R object (similar to info in Python):\n")
str(mtcars)

cat("\n", "5) Display column names (see notes above):\n")
names(mtcars)

cat("\n", "6) Display 1st record/row with column names (see notes above):\n")
mtcars[1,]

cat("\n", "7) Display 2nd column data (mpg), using column number:\n", "Note: does *not* include column name (see notes above)\n")
mtcars[,2]

cat("\n", "8) Display column data (cyl), using column name:\n", "Note: return does *not* display column name\n")
mtcars$cyl

cat("\n", "9) Display row/column data (3,4), that is, one field, using square bracket notation (see above):\n")
mtcars[3,4]

cat("\n", "10) Display all data for cars having greater than 4 cylinders:\n")
mtcars[mtcars$cyl > 4,]

cat("\n", "11) Display all cars having more than 4 cylinders *and* greater than 4 gears:\n")
mtcars[mtcars$cyl > 4 & mtcars$gear > 4,]

cat("\n", "12) Display all cars having more than 4 cylinders *and* exactly 4 gears:\n")
mtcars[mtcars$cyl > 4 & mtcars$gear == 4,]

cat("\n", "13) Display all cars having more than 4 cylinders *or* exactly 4 gears:\n")
mtcars[mtcars$cyl > 4 | mtcars$gear == 4,]

cat("\n", "14) Display all cars having more than 4 cylinders that do *not* have 4 gears:\n")
mtcars[mtcars$cyl > 4 & mtcars$gear != 4,]

cat("\n", "15) Display total number of rows (only the number):\n")
nrow(mtcars)

cat("\n", "16) Display total number of columns (only the number):\n")
ncol(mtcars)

cat("\n", "17) Display total number of dimensions (i.e., rows and columns):\n")
dim(mtcars)

cat("\n", "18) Display column names:\n")
names(mtcars)

cat("\n", "19) Get mean, median, minimum, maximum, quantiles, variance, and standard deviation of horsepower:\n", "Note: Remove any missing values.\n")
cat("  a. Mean: "); print(mean(mtcars$hp, na.rm=TRUE))
cat("  b. Median: "); print(median(mtcars$hp, na.rm=TRUE))
cat("  c. Min: "); print(min(mtcars$hp, na.rm=TRUE))
cat("  d. Max: "); print(max(mtcars$hp, na.rm=TRUE))
cat("  e. Quantile:\n"); print(quantile(mtcars$hp, na.rm=TRUE))
cat("  f. Variance: "); print(var(mtcars$hp, na.rm=TRUE))
cat("  g. Standard Deviation: "); print(sd(mtcars$hp, na.rm=TRUE))

cat("\n", "20) summary() function prints min, max, mean, median, and quantiles (also, number of NA's, if any.):\n")
summary(mtcars$hp)

cat("\n", "Two plots (*must* include *your* name in title): 1) Uses ggplot(); 2) Uses plot()\n")

# Plot 1: ggplot() - save to file
png(filename = "plot_disp_and_mpg_1.png", width = 800, height = 600)
print(ggplot(mtcars, aes(x = disp, y = mpg, colour = cyl)) +
        geom_point() +
        labs(title = "Wyatt Campbell: Displacement vs MPG", x = "Displacement", y = "MPG"))
dev.off()

# Plot 2: plot() - save to file
png(filename = "plot_disp_and_mpg_2.png", width = 800, height = 600)
plot(mtcars$wt, mtcars$mpg,
     main = "Wyatt Campbell: Weight vs MPG",
     xlab = "Weight in Thousands",
     ylab = "MPG")
dev.off()

# Display number of diversions currently set (prints [1] 1, since output is still diverted to file):
sink.number()

# Release file:
sink()

# Or...
# Use sink.number() to retrieve number of diversions set--for example, if sink() to multiple files.
# Then call sink that many times. UDF below releases *all* diversions:
sink.reset <- function(){
  for(i in seq_len(sink.number())){
    sink(NULL)
  }
}

# call UDF above:
sink.reset()

# stores entire workspace to file named .RData by default. Ensures won't lose work!
# next R restart workspace will be loaded
save.image()

# quit()
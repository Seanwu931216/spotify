# 1. 讀取資料
df <- read.csv("Airline Dataset Updated - v2.csv", stringsAsFactors = FALSE)

# 2. 清理欄位
df$Gender <- trimws(tolower(df$Gender))
df$Gender[df$Gender == "male"] <- "Male"
df$Gender[df$Gender == "female"] <- "Female"
df$Age <- as.numeric(df$Age)

# 移除沒有年齡的資料
df <- df[!is.na(df$Age), ]

# 3. 統計
male_count <- sum(df$Gender == "Male", na.rm = TRUE)
female_count <- sum(df$Gender == "Female", na.rm = TRUE)

male_age_avg <- mean(df$Age[df$Gender == "Male"], na.rm = TRUE)
female_age_avg <- mean(df$Age[df$Gender == "Female"], na.rm = TRUE)

top_nationalities <- head(sort(table(df$Nationality), decreasing = TRUE), 10)

# 4. 印出結果
cat("Male passengers:", male_count, "\n")
cat("Female passengers:", female_count, "\n")
cat("Average Male Age:", round(male_age_avg, 2), "\n")
cat("Average Female Age:", round(female_age_avg, 2), "\n")
top_n <- head(sort(table(df$Nationality), decreasing = TRUE), 10)
output <- paste0(seq_along(top_n), ". ", names(top_n), ": ", top_n)
cat("Top 10 Nationalities:\n")
cat(paste(output, collapse = "\n"))

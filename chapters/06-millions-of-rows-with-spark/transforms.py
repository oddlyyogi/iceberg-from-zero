import datetime as dt

from pyiceberg import transforms as tf
from pyiceberg.types import IntegerType, StringType, TimestamptzType

when = dt.datetime(2026, 11, 3, 14, 25, tzinfo=dt.timezone.utc)
micros = int(when.timestamp() * 1_000_000)
ts = TimestamptzType()

for t in (tf.YearTransform(), tf.MonthTransform(),
          tf.DayTransform(), tf.HourTransform()):
    value = t.transform(ts)(micros)
    print(f"{str(t):6} {value:>7} -> {t.to_human_string(ts, value)}")

bucket = tf.BucketTransform(16).transform(IntegerType())(17)
print("bucket[16] of station 17 ->", bucket)
short = tf.TruncateTransform(3).transform(StringType())("electric")
print("truncate[3] of 'electric' ->", short)

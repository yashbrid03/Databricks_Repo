import dlt

@dlt.table
def dimartist_stage():
  df = spark.readStream.table("databricks_catalog.silver.dimartist")
  return df

dlt.create_streaming_table("dimartist")

dlt.create_auto_cdc_flow(
  target = "dimartist",
  source = "dimartist_stage",
  keys = ["artist_id"],
  sequence_by = "updated_at",
  stored_as_scd_type = 2,
  track_history_except_column_list = None,
  name = None,
  once = False
)
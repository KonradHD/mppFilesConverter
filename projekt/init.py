import pandas 
import numpy 
import aspose.tasks as task 


proj = task.Project("file.mpp")

proj.save("output.xlms", task.saving.SaveFileFormat.XLMS)
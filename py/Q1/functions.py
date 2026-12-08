''' functions that both programs will use go here, i.e. funcs to prepare data
want func(s?) to take images and return a data file spreadsheet style with each row/sample 
being an image, and each column/feature being a respective pixel value. Features Matrix.
'''
import pandas as pd
import numpy as np
import os
from PIL import Image
import cv2

# want a function that takes images and converts to 1d array

def imagestoDF(images): # array of images, where each image is itself a 2d array of greyscale pixel vals
    # images should be from imagesAndLabels func
    image_arrays = [img.flatten() for img in images] #convert each image to 1d array 
    df = pd.DataFrame(image_arrays)
    return df #df is as good as any format for this methinks



#want a function that returns an array of all the images in the data folder, and their labels (1d array)

def imagesAndLabels(dataFolder):
  images = []  #set up empty list for images(2d array) and labels
  labels = []
  rotations = [cv2.ROTATE_90_CLOCKWISE, cv2.ROTATE_180, cv2.ROTATE_90_COUNTERCLOCKWISE]
  # so that code below can loop through rotations on original images
  for label in os.listdir(dataFolder):
    count = 0
    labelFolder = os.path.join(dataFolder,label)
    for imageFile in os.listdir(labelFolder): # for each label(folder, galaxy/star) and each image:
          imgPath = os.path.join(labelFolder,imageFile)
          img = Image.open(imgPath).convert('L') # convert to grayscale
          images.append(np.array(img))# then convert to 2d array and append to list
          labels.append(label)
          count +=1
    for imageFile in os.listdir(labelFolder):
        if count < 3500:
         for rotation in rotations:
                imgPath = os.path.join(labelFolder,imageFile)                  
                img = Image.open(imgPath).convert('L') # convert to grayscale
                images.append(cv2.rotate(np.array(img),rotation))
                labels.append(label)
                count +=1
                if count == 3500: break
        
 
  ''' want an extra line or two that beefs out the galaxies with rotations if label = galaxy
   maybe beef out both stars and galaxies to the same number? keep adding rotations until some count is met
  use cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
   920 galaxies, so max amount before we get repeats is 920*4 = 3680. there are 3044 stars so they barely even need beefing
  while loop, let's arbitrarily choose 3500 as the number we're gunning for
  '''
  return images, labels 




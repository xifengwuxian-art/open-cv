import cv2
image = cv2.imread('C:/Users/xifen/Desktop/python/class7/example.jpg')

# Convert the image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Resize the grayscale image to 224x224
resized_image = cv2.iresize(gray_image, (224, 224))

cv2.imshow('Processed Image',resized_image)
key = cv2.waitKey(0)

if key == ord('s'):
    cv2.imwrite('greyscale_resized_image.jpg',resized_image)
    print("image saved")
else:
    print("image not saved")

cv2.destroyAllWindows()
# Print processed image properties
print(f"Processed Image Dimensions: {resized_image.shape}")

import cv2,numpy as np,sys
h=int(sys.argv[2]);I=[cv2.imread(p) for p in sys.argv[3:]];cv2.imwrite(sys.argv[1],np.hstack([cv2.resize(i,(int(h*i.shape[1]/i.shape[0]),h),interpolation=cv2.INTER_AREA) for i in I]))

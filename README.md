Last updated: 2026-12-05

# مكتبة ncnn للغة APL

مكتبة ncnn للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ncnn`.

## التثبيت

```
عمار مكتبة تحميل ncnn
```

أو من داخل مشروعك:

```apl
استورد ncnn
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ncnn`، فلازم تكون متسطبة:

```
pip install ncnn
```

## الكلمات اللي بتضيفها

**196 عنصراً عربياً** (الدوال: 196، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نكن_موديل_زو_بيلينيتسد_بيلي_نيت_SSD` | `ncnn.model_zoo.peleenetssd.PeleeNet_SSD` | دالة |
| `نكن_موديل_زو_رفكن_RFCN` | `ncnn.model_zoo.rfcn.RFCN` | دالة |
| `نكن_موديل_زو_رفكن_RFCN_نمس_مرتب_بوكسيس` | `ncnn.model_zoo.rfcn.RFCN.nms_sorted_bboxes` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك` | `ncnn.model_zoo.retinaface.RetinaFace` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك_جينيرات_انتشورس` | `ncnn.model_zoo.retinaface.RetinaFace.generate_anchors` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك_جينيرات_بروبوسالس` | `ncnn.model_zoo.retinaface.RetinaFace.generate_proposals` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك_ديتيكت_ستريد_16` | `ncnn.model_zoo.retinaface.RetinaFace.detect_stride16` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك_ديتيكت_ستريد_32` | `ncnn.model_zoo.retinaface.RetinaFace.detect_stride32` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك_ديتيكت_ستريد_8` | `ncnn.model_zoo.retinaface.RetinaFace.detect_stride8` | دالة |
| `نكن_موديل_زو_ريتينافاك_ريتينا_فاك_نمس_مرتب_بوكسيس` | `ncnn.model_zoo.retinaface.RetinaFace.nms_sorted_bboxes` | دالة |
| `نكن_موديل_زو_سكويزينيت_سكويز_نيت` | `ncnn.model_zoo.squeezenet.SqueezeNet` | دالة |
| `نكن_موديل_زو_سكويزينيتسد_سكويز_نيت_SSD` | `ncnn.model_zoo.squeezenetssd.SqueezeNet_SSD` | دالة |
| `نكن_موديل_زو_سيمبليبوس_سيمبل_بوس` | `ncnn.model_zoo.simplepose.SimplePose` | دالة |
| `نكن_موديل_زو_شوفلينيتف_2_شوفل_نيت_V_2` | `ncnn.model_zoo.shufflenetv2.ShuffleNetV2` | دالة |
| `نكن_موديل_زو_فاستيركن_فاستير_RCNN` | `ncnn.model_zoo.fasterrcnn.Faster_RCNN` | دالة |
| `نكن_موديل_زو_فاستيركن_فاستير_RCNN_نمس_مرتب_بوكسيس` | `ncnn.model_zoo.fasterrcnn.Faster_RCNN.nms_sorted_bboxes` | دالة |
| `نكن_موديل_زو_موبيلينيتسد_موبيل_نيت_SSD` | `ncnn.model_zoo.mobilenetssd.MobileNet_SSD` | دالة |
| `نكن_موديل_زو_موبيلينيتف_2_سدليت_موبيل_نيت_V_2_SSD_ليت` | `ncnn.model_zoo.mobilenetv2ssdlite.MobileNetV2_SSDLite` | دالة |
| `نكن_موديل_زو_موبيلينيتف_2_سدليت_نوب` | `ncnn.model_zoo.mobilenetv2ssdlite.Noop` | دالة |
| `نكن_موديل_زو_موبيلينيتف_2_سدليت_نوب_لير_كريتور` | `ncnn.model_zoo.mobilenetv2ssdlite.Noop_layer_creator` | دالة |
| `نكن_موديل_زو_موبيلينيتف_3_سدليت_قيّد` | `ncnn.model_zoo.mobilenetv3ssdlite.clamp` | دالة |
| `نكن_موديل_زو_موبيلينيتف_3_سدليت_موبيل_نيت_V_3_SSD_ليت` | `ncnn.model_zoo.mobilenetv3ssdlite.MobileNetV3_SSDLite` | دالة |
| `نكن_موديل_زو_موديل_زو_جلب_موديل` | `ncnn.model_zoo.model_zoo.get_model` | دالة |
| `نكن_موديل_زو_موديل_زو_جلب_موديل_قائمة` | `ncnn.model_zoo.model_zoo.get_model_list` | دالة |
| `نكن_موديل_زو_موديل_ستور_بورج` | `ncnn.model_zoo.model_store.purge` | دالة |
| `نكن_موديل_زو_موديل_ستور_جلب_موديل_ملف` | `ncnn.model_zoo.model_store.get_model_file` | دالة |
| `نكن_موديل_زو_موديل_ستور_شورت_هاش` | `ncnn.model_zoo.model_store.short_hash` | دالة |
| `نكن_موديل_زو_موديل_ستور_ميرج_ملف` | `ncnn.model_zoo.model_store.merge_file` | دالة |
| `نكن_موديل_زو_نانوديت_نانو_ديت` | `ncnn.model_zoo.nanodet.NanoDet` | دالة |
| `نكن_موديل_زو_يولاكت_يولاكت` | `ncnn.model_zoo.yolact.Yolact` | دالة |
| `نكن_موديل_زو_يولاكت_يولاكت_ديتيكت` | `ncnn.model_zoo.yolact.Yolact.detect` | دالة |
| `نكن_موديل_زو_يولاكت_يولاكت_ديكود` | `ncnn.model_zoo.yolact.Yolact.decode` | دالة |
| `نكن_موديل_زو_يولاكت_يولاكت_ماك_بريورس` | `ncnn.model_zoo.yolact.Yolact.make_priors` | دالة |
| `نكن_موديل_زو_يولوف_2_موبيل_نيت_يولو_V_2` | `ncnn.model_zoo.yolov2.MobileNet_YoloV2` | دالة |
| `نكن_موديل_زو_يولوف_3_موبيل_نيت_V_2_يولو_V_3` | `ncnn.model_zoo.yolov3.MobileNetV2_YoloV3` | دالة |
| `نكن_موديل_زو_يولوف_4_يولو_V_4` | `ncnn.model_zoo.yolov4.YoloV4` | دالة |
| `نكن_موديل_زو_يولوف_4_يولو_V_4_أساس` | `ncnn.model_zoo.yolov4.YoloV4_Base` | دالة |
| `نكن_موديل_زو_يولوف_4_يولو_V_4_تيني` | `ncnn.model_zoo.yolov4.YoloV4_Tiny` | دالة |
| `نكن_موديل_زو_يولوف_5_يولو_V_5_س` | `ncnn.model_zoo.yolov5.YoloV5s` | دالة |
| `نكن_موديل_زو_يولوف_5_يولو_V_5_س_نون_أقصى_سوبريسيون` | `ncnn.model_zoo.yolov5.YoloV5s.non_max_suppression` | دالة |
| `نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس` | `ncnn.model_zoo.yolov5.YoloV5Focus` | دالة |
| `نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس_فوروارد` | `ncnn.model_zoo.yolov5.YoloV5Focus.forward` | دالة |
| `نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس_لير_ديستروير` | `ncnn.model_zoo.yolov5.YoloV5Focus_layer_destroyer` | دالة |
| `نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس_لير_كريتور` | `ncnn.model_zoo.yolov5.YoloV5Focus_layer_creator` | دالة |
| `نكن_موديل_زو_يولوف_7_IOU` | `ncnn.model_zoo.yolov7.IOU` | دالة |
| `نكن_موديل_زو_يولوف_7_NMS` | `ncnn.model_zoo.yolov7.NMS` | دالة |
| `نكن_موديل_زو_يولوف_7_سيجمويد` | `ncnn.model_zoo.yolov7.sigmoid` | دالة |
| `نكن_موديل_زو_يولوف_7_كالك_تقاطع` | `ncnn.model_zoo.yolov7.calcIntersection` | دالة |
| `نكن_موديل_زو_يولوف_7_كالك_وفيرلاب` | `ncnn.model_zoo.yolov7.calcOverlap` | دالة |
| `نكن_موديل_زو_يولوف_7_يولو_V_7_أساس` | `ncnn.model_zoo.yolov7.YoloV7_Base` | دالة |
| `نكن_موديل_زو_يولوف_7_يولو_V_7_تيني` | `ncnn.model_zoo.yolov7.YoloV7_Tiny` | دالة |
| `نكن_موديل_زو_يولوف_8_يولو_V_8_س` | `ncnn.model_zoo.yolov8.YoloV8s` | دالة |
| `نكن_موديل_زو_يولوف_8_يولو_V_8_س_نون_أقصى_سوبريسيون` | `ncnn.model_zoo.yolov8.YoloV8s.non_max_suppression` | دالة |
| `نكن_نكن_الوكاتور` | `ncnn.ncnn.Allocator` | دالة |
| `نكن_نكن_بارام_قاموس` | `ncnn.ncnn.ParamDict` | دالة |
| `نكن_نكن_بارام_قاموس_جلب` | `ncnn.ncnn.ParamDict.get` | دالة |
| `نكن_نكن_بارام_قاموس_ضبط` | `ncnn.ncnn.ParamDict.set` | دالة |
| `نكن_نكن_بارام_قاموس_نوع` | `ncnn.ncnn.ParamDict.type` | دالة |
| `نكن_نكن_بلوب` | `ncnn.ncnn.Blob` | دالة |
| `نكن_نكن_بوردير_نوع` | `ncnn.ncnn.BorderType` | دالة |
| `نكن_نكن_بول_الوكاتور` | `ncnn.ncnn.PoolAllocator` | دالة |
| `نكن_نكن_بول_الوكاتور_امسح` | `ncnn.ncnn.PoolAllocator.clear` | دالة |
| `نكن_نكن_بول_الوكاتور_ضبط_حجم_كومبار_راتيو` | `ncnn.ncnn.PoolAllocator.set_size_compare_ratio` | دالة |
| `نكن_نكن_بول_الوكاتور_فاست_فري` | `ncnn.ncnn.PoolAllocator.fastFree` | دالة |
| `نكن_نكن_بول_الوكاتور_فاست_مالوك` | `ncnn.ncnn.PoolAllocator.fastMalloc` | دالة |
| `نكن_نكن_بيانات_ريدير` | `ncnn.ncnn.DataReader` | دالة |
| `نكن_نكن_بيانات_ريدير_اقرأ` | `ncnn.ncnn.DataReader.read` | دالة |
| `نكن_نكن_بيانات_ريدير_سكان` | `ncnn.ncnn.DataReader.scan` | دالة |
| `نكن_نكن_بيانات_ريدير_فروم_يمبتي` | `ncnn.ncnn.DataReaderFromEmpty` | دالة |
| `نكن_نكن_بيانات_ريدير_فروم_يمبتي_اقرأ` | `ncnn.ncnn.DataReaderFromEmpty.read` | دالة |
| `نكن_نكن_بيانات_ريدير_فروم_يمبتي_سكان` | `ncnn.ncnn.DataReaderFromEmpty.scan` | دالة |
| `نكن_نكن_جبو_معلومات` | `ncnn.ncnn.GpuInfo` | دالة |
| `نكن_نكن_جبو_معلومات_ابي_فيرسيون` | `ncnn.ncnn.GpuInfo.api_version` | دالة |
| `نكن_نكن_جبو_معلومات_بيبيلين_ذاكرة_مؤقتة_ويد` | `ncnn.ncnn.GpuInfo.pipeline_cache_uuid` | دالة |
| `نكن_نكن_جبو_معلومات_دريفير_فيرسيون` | `ncnn.ncnn.GpuInfo.driver_version` | دالة |
| `نكن_نكن_جبو_معلومات_ديفيك_اسم` | `ncnn.ncnn.GpuInfo.device_name` | دالة |
| `نكن_نكن_جبو_معلومات_ديفيك_يد` | `ncnn.ncnn.GpuInfo.device_id` | دالة |
| `نكن_نكن_جبو_معلومات_فيندور_يد` | `ncnn.ncnn.GpuInfo.vendor_id` | دالة |
| `نكن_نكن_جبو_معلومات_نوع` | `ncnn.ncnn.GpuInfo.type` | دالة |
| `نكن_نكن_خيار` | `ncnn.ncnn.Option` | دالة |
| `نكن_نكن_فك_الوكاتور` | `ncnn.ncnn.VkAllocator` | دالة |
| `نكن_نكن_فك_بلوب_الوكاتور` | `ncnn.ncnn.VkBlobAllocator` | دالة |
| `نكن_نكن_فك_بلوب_الوكاتور_امسح` | `ncnn.ncnn.VkBlobAllocator.clear` | دالة |
| `نكن_نكن_فك_بلوب_الوكاتور_فاست_فري` | `ncnn.ncnn.VkBlobAllocator.fastFree` | دالة |
| `نكن_نكن_فك_بلوب_الوكاتور_فاست_مالوك` | `ncnn.ncnn.VkBlobAllocator.fastMalloc` | دالة |
| `نكن_نكن_فك_بوفير_ميموري` | `ncnn.ncnn.VkBufferMemory` | دالة |
| `نكن_نكن_فك_ستاجينج_الوكاتور` | `ncnn.ncnn.VkStagingAllocator` | دالة |
| `نكن_نكن_فك_ستاجينج_الوكاتور_امسح` | `ncnn.ncnn.VkStagingAllocator.clear` | دالة |
| `نكن_نكن_فك_ستاجينج_الوكاتور_ضبط_حجم_كومبار_راتيو` | `ncnn.ncnn.VkStagingAllocator.set_size_compare_ratio` | دالة |
| `نكن_نكن_فك_ستاجينج_الوكاتور_فاست_فري` | `ncnn.ncnn.VkStagingAllocator.fastFree` | دالة |
| `نكن_نكن_فك_ستاجينج_الوكاتور_فاست_مالوك` | `ncnn.ncnn.VkStagingAllocator.fastMalloc` | دالة |
| `نكن_نكن_فك_ويغت_الوكاتور` | `ncnn.ncnn.VkWeightAllocator` | دالة |
| `نكن_نكن_فك_ويغت_الوكاتور_امسح` | `ncnn.ncnn.VkWeightAllocator.clear` | دالة |
| `نكن_نكن_فك_ويغت_الوكاتور_فاست_فري` | `ncnn.ncnn.VkWeightAllocator.fastFree` | دالة |
| `نكن_نكن_فك_ويغت_الوكاتور_فاست_مالوك` | `ncnn.ncnn.VkWeightAllocator.fastMalloc` | دالة |
| `نكن_نكن_فك_ويغت_ستاجينج_الوكاتور` | `ncnn.ncnn.VkWeightStagingAllocator` | دالة |
| `نكن_نكن_فك_ويغت_ستاجينج_الوكاتور_فاست_فري` | `ncnn.ncnn.VkWeightStagingAllocator.fastFree` | دالة |
| `نكن_نكن_فك_ويغت_ستاجينج_الوكاتور_فاست_مالوك` | `ncnn.ncnn.VkWeightStagingAllocator.fastMalloc` | دالة |
| `نكن_نكن_فك_يماج_ميموري` | `ncnn.ncnn.VkImageMemory` | دالة |
| `نكن_نكن_فولكان_ديفيك` | `ncnn.ncnn.VulkanDevice` | دالة |
| `نكن_نكن_فولكان_ديفيك_اكوير_بلوب_الوكاتور` | `ncnn.ncnn.VulkanDevice.acquire_blob_allocator` | دالة |
| `نكن_نكن_فولكان_ديفيك_اكوير_ستاجينج_الوكاتور` | `ncnn.ncnn.VulkanDevice.acquire_staging_allocator` | دالة |
| `نكن_نكن_فولكان_ديفيك_جلب_هيب_بودجيت` | `ncnn.ncnn.VulkanDevice.get_heap_budget` | دالة |
| `نكن_نكن_فولكان_ديفيك_ريكليم_بلوب_الوكاتور` | `ncnn.ncnn.VulkanDevice.reclaim_blob_allocator` | دالة |
| `نكن_نكن_فولكان_ديفيك_ريكليم_ستاجينج_الوكاتور` | `ncnn.ncnn.VulkanDevice.reclaim_staging_allocator` | دالة |
| `نكن_نكن_فولكان_ديفيك_معلومات` | `ncnn.ncnn.VulkanDevice.info` | دالة |
| `نكن_نكن_لير` | `ncnn.ncnn.Layer` | دالة |
| `نكن_نكن_لير_إنشاء_بيبيلين` | `ncnn.ncnn.Layer.create_pipeline` | دالة |
| `نكن_نكن_لير_حمّل_بارام` | `ncnn.ncnn.Layer.load_param` | دالة |
| `نكن_نكن_لير_حمّل_موديل` | `ncnn.ncnn.Layer.load_model` | دالة |
| `نكن_نكن_لير_ديستروي_بيبيلين` | `ncnn.ncnn.Layer.destroy_pipeline` | دالة |
| `نكن_نكن_لير_فوروارد` | `ncnn.ncnn.Layer.forward` | دالة |
| `نكن_نكن_لير_فوروارد_ينبلاك` | `ncnn.ncnn.Layer.forward_inplace` | دالة |
| `نكن_نكن_مات` | `ncnn.ncnn.Mat` | دالة |
| `نكن_نكن_مات_إجمالي` | `ncnn.ncnn.Mat.total` | دالة |
| `نكن_نكن_مات_إنشاء` | `ncnn.ncnn.Mat.create` | دالة |
| `نكن_نكن_مات_إنشاء_ليك` | `ncnn.ncnn.Mat.create_like` | دالة |
| `نكن_نكن_مات_ادريف` | `ncnn.ncnn.Mat.addref` | دالة |
| `نكن_نكن_مات_باتش` | `ncnn.ncnn.Mat.batch` | دالة |
| `نكن_نكن_مات_تشانيل` | `ncnn.ncnn.Mat.channel` | دالة |
| `نكن_نكن_مات_تشانيل_مدى` | `ncnn.ncnn.Mat.channel_range` | دالة |
| `نكن_نكن_مات_ديبث` | `ncnn.ncnn.Mat.depth` | دالة |
| `نكن_نكن_مات_ديبث_مدى` | `ncnn.ncnn.Mat.depth_range` | دالة |
| `نكن_نكن_مات_رو` | `ncnn.ncnn.Mat.row` | دالة |
| `نكن_نكن_مات_رو_مدى` | `ncnn.ncnn.Mat.row_range` | دالة |
| `نكن_نكن_مات_ريشاب` | `ncnn.ncnn.Mat.reshape` | دالة |
| `نكن_نكن_مات_ريليس` | `ncnn.ncnn.Mat.release` | دالة |
| `نكن_نكن_مات_سوبستراكت_متوسط_نورماليز` | `ncnn.ncnn.Mat.substract_mean_normalize` | دالة |
| `نكن_نكن_مات_شاب` | `ncnn.ncnn.Mat.shape` | دالة |
| `نكن_نكن_مات_فروم_بيكسيلس` | `ncnn.ncnn.Mat.from_pixels` | دالة |
| `نكن_نكن_مات_فروم_بيكسيلس_روي` | `ncnn.ncnn.Mat.from_pixels_roi` | دالة |
| `نكن_نكن_مات_فروم_بيكسيلس_روي_ريسيز` | `ncnn.ncnn.Mat.from_pixels_roi_resize` | دالة |
| `نكن_نكن_مات_فروم_بيكسيلس_ريسيز` | `ncnn.ncnn.Mat.from_pixels_resize` | دالة |
| `نكن_نكن_مات_فيل` | `ncnn.ncnn.Mat.fill` | دالة |
| `نكن_نكن_مات_كلون` | `ncnn.ncnn.Mat.clone` | دالة |
| `نكن_نكن_مات_كلون_فروم` | `ncnn.ncnn.Mat.clone_from` | دالة |
| `نكن_نكن_مات_مدى` | `ncnn.ncnn.Mat.range` | دالة |
| `نكن_نكن_مات_نومبي` | `ncnn.ncnn.Mat.numpy` | دالة |
| `نكن_نكن_مات_يليمبيتس` | `ncnn.ncnn.Mat.elembits` | دالة |
| `نكن_نكن_مات_يمبتي` | `ncnn.ncnn.Mat.empty` | دالة |
| `نكن_نكن_موديل_بين` | `ncnn.ncnn.ModelBin` | دالة |
| `نكن_نكن_موديل_بين_حمّل` | `ncnn.ncnn.ModelBin.load` | دالة |
| `نكن_نكن_موديل_بين_فروم_بيانات_ريدير` | `ncnn.ncnn.ModelBinFromDataReader` | دالة |
| `نكن_نكن_موديل_بين_فروم_بيانات_ريدير_حمّل` | `ncnn.ncnn.ModelBinFromDataReader.load` | دالة |
| `نكن_نكن_موديل_بين_فروم_مات_اري` | `ncnn.ncnn.ModelBinFromMatArray` | دالة |
| `نكن_نكن_موديل_بين_فروم_مات_اري_حمّل` | `ncnn.ncnn.ModelBinFromMatArray.load` | دالة |
| `نكن_نكن_نيت` | `ncnn.ncnn.Net` | دالة |
| `نكن_نكن_نيت_إنشاء_يكستراكتور` | `ncnn.ncnn.Net.create_extractor` | دالة |
| `نكن_نكن_نيت_امسح` | `ncnn.ncnn.Net.clear` | دالة |
| `نكن_نكن_نيت_اوتبوت_ناميس` | `ncnn.ncnn.Net.output_names` | دالة |
| `نكن_نكن_نيت_اوتبوت_ينديكسيس` | `ncnn.ncnn.Net.output_indexes` | دالة |
| `نكن_نكن_نيت_بلوبس` | `ncnn.ncnn.Net.blobs` | دالة |
| `نكن_نكن_نيت_حمّل_بارام` | `ncnn.ncnn.Net.load_param` | دالة |
| `نكن_نكن_نيت_حمّل_بارام_بين` | `ncnn.ncnn.Net.load_param_bin` | دالة |
| `نكن_نكن_نيت_حمّل_بارام_ميم` | `ncnn.ncnn.Net.load_param_mem` | دالة |
| `نكن_نكن_نيت_حمّل_موديل` | `ncnn.ncnn.Net.load_model` | دالة |
| `نكن_نكن_نيت_حمّل_موديل_ميم` | `ncnn.ncnn.Net.load_model_mem` | دالة |
| `نكن_نكن_نيت_ريجيستير_كوستوم_لير` | `ncnn.ncnn.Net.register_custom_layer` | دالة |
| `نكن_نكن_نيت_ضبط_فولكان_ديفيك` | `ncnn.ncnn.Net.set_vulkan_device` | دالة |
| `نكن_نكن_نيت_فولكان_ديفيك` | `ncnn.ncnn.Net.vulkan_device` | دالة |
| `نكن_نكن_نيت_ليرس` | `ncnn.ncnn.Net.layers` | دالة |
| `نكن_نكن_نيت_ينبوت_ناميس` | `ncnn.ncnn.Net.input_names` | دالة |
| `نكن_نكن_نيت_ينبوت_ينديكسيس` | `ncnn.ncnn.Net.input_indexes` | دالة |
| `نكن_نكن_ونلوكيد_بول_الوكاتور` | `ncnn.ncnn.UnlockedPoolAllocator` | دالة |
| `نكن_نكن_ونلوكيد_بول_الوكاتور_امسح` | `ncnn.ncnn.UnlockedPoolAllocator.clear` | دالة |
| `نكن_نكن_ونلوكيد_بول_الوكاتور_ضبط_حجم_كومبار_راتيو` | `ncnn.ncnn.UnlockedPoolAllocator.set_size_compare_ratio` | دالة |
| `نكن_نكن_ونلوكيد_بول_الوكاتور_فاست_فري` | `ncnn.ncnn.UnlockedPoolAllocator.fastFree` | دالة |
| `نكن_نكن_ونلوكيد_بول_الوكاتور_فاست_مالوك` | `ncnn.ncnn.UnlockedPoolAllocator.fastMalloc` | دالة |
| `نكن_نكن_يكستراكتور` | `ncnn.ncnn.Extractor` | دالة |
| `نكن_نكن_يكستراكتور_امسح` | `ncnn.ncnn.Extractor.clear` | دالة |
| `نكن_نكن_يكستراكتور_ضبط_بلوب_الوكاتور` | `ncnn.ncnn.Extractor.set_blob_allocator` | دالة |
| `نكن_نكن_يكستراكتور_ضبط_كفكاتش_أقصى_سيقلين_هينت` | `ncnn.ncnn.Extractor.set_kvcache_max_seqlen_hint` | دالة |
| `نكن_نكن_يكستراكتور_ضبط_كفكاتش_الوكاتور` | `ncnn.ncnn.Extractor.set_kvcache_allocator` | دالة |
| `نكن_نكن_يكستراكتور_ضبط_ليغت_نمط` | `ncnn.ncnn.Extractor.set_light_mode` | دالة |
| `نكن_نكن_يكستراكتور_ضبط_وركسباك_الوكاتور` | `ncnn.ncnn.Extractor.set_workspace_allocator` | دالة |
| `نكن_نكن_يكستراكتور_يكستراكت` | `ncnn.ncnn.Extractor.extract` | دالة |
| `نكن_نكن_يكستراكتور_ينبوت` | `ncnn.ncnn.Extractor.input` | دالة |
| `نكن_وتيلس_فونكتيونال_اري_من` | `ncnn.utils.functional.area_of` | دالة |
| `نكن_وتيلس_فونكتيونال_سوفتماكس` | `ncnn.utils.functional.softmax` | دالة |
| `نكن_وتيلس_فونكتيونال_سيجمويد` | `ncnn.utils.functional.sigmoid` | دالة |
| `نكن_وتيلس_فونكتيونال_كسيكسي_2_كسيوه` | `ncnn.utils.functional.xyxy2xywh` | دالة |
| `نكن_وتيلس_فونكتيونال_كسيوه_2_كسيكسي` | `ncnn.utils.functional.xywh2xyxy` | دالة |
| `نكن_وتيلس_فونكتيونال_ماك_جريد` | `ncnn.utils.functional.make_grid` | دالة |
| `نكن_وتيلس_فونكتيونال_نمس` | `ncnn.utils.functional.nms` | دالة |
| `نكن_وتيلس_فونكتيونال_ياو_من` | `ncnn.utils.functional.iou_of` | دالة |
| `نكن_وتيلس_فيسوال_برينت_توبك` | `ncnn.utils.visual.print_topk` | دالة |
| `نكن_وتيلس_فيسوال_دراو_بوس` | `ncnn.utils.visual.draw_pose` | دالة |
| `نكن_وتيلس_فيسوال_دراو_ديتيكتيون_وبجيكتس` | `ncnn.utils.visual.draw_detection_objects` | دالة |
| `نكن_وتيلس_فيسوال_دراو_فاسيوبجيكتس` | `ncnn.utils.visual.draw_faceobjects` | دالة |
| `نكن_وتيلس_وبجيكتس_بوينت` | `ncnn.utils.objects.Point` | دالة |
| `نكن_وتيلس_وبجيكتس_ديتيكت_وبجيكت` | `ncnn.utils.objects.Detect_Object` | دالة |
| `نكن_وتيلس_وبجيكتس_ريكت` | `ncnn.utils.objects.Rect` | دالة |
| `نكن_وتيلس_وبجيكتس_ريكت_اري` | `ncnn.utils.objects.Rect.area` | دالة |
| `نكن_وتيلس_وبجيكتس_ريكت_تقاطع_اري` | `ncnn.utils.objects.Rect.intersection_area` | دالة |
| `نكن_وتيلس_وبجيكتس_فاك_وبجيكت` | `ncnn.utils.objects.Face_Object` | دالة |
| `نكن_وتيلس_وبجيكتس_مفتاح_بوينت` | `ncnn.utils.objects.KeyPoint` | دالة |

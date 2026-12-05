"""مولّد تلقائياً — مكتبة ncnn لـ APL.

مكتبة ncnn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ncnn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NCNN_FUNCS = {
    "نكن_موديل_زو_بيلينيتسد_بيلي_نيت_SSD": "ncnn.model_zoo.peleenetssd.PeleeNet_SSD",
    "نكن_موديل_زو_رفكن_RFCN": "ncnn.model_zoo.rfcn.RFCN",
    "نكن_موديل_زو_رفكن_RFCN_نمس_مرتب_بوكسيس": "ncnn.model_zoo.rfcn.RFCN.nms_sorted_bboxes",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك": "ncnn.model_zoo.retinaface.RetinaFace",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك_جينيرات_انتشورس": "ncnn.model_zoo.retinaface.RetinaFace.generate_anchors",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك_جينيرات_بروبوسالس": "ncnn.model_zoo.retinaface.RetinaFace.generate_proposals",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك_ديتيكت_ستريد_16": "ncnn.model_zoo.retinaface.RetinaFace.detect_stride16",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك_ديتيكت_ستريد_32": "ncnn.model_zoo.retinaface.RetinaFace.detect_stride32",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك_ديتيكت_ستريد_8": "ncnn.model_zoo.retinaface.RetinaFace.detect_stride8",
    "نكن_موديل_زو_ريتينافاك_ريتينا_فاك_نمس_مرتب_بوكسيس": "ncnn.model_zoo.retinaface.RetinaFace.nms_sorted_bboxes",
    "نكن_موديل_زو_سكويزينيت_سكويز_نيت": "ncnn.model_zoo.squeezenet.SqueezeNet",
    "نكن_موديل_زو_سكويزينيتسد_سكويز_نيت_SSD": "ncnn.model_zoo.squeezenetssd.SqueezeNet_SSD",
    "نكن_موديل_زو_سيمبليبوس_سيمبل_بوس": "ncnn.model_zoo.simplepose.SimplePose",
    "نكن_موديل_زو_شوفلينيتف_2_شوفل_نيت_V_2": "ncnn.model_zoo.shufflenetv2.ShuffleNetV2",
    "نكن_موديل_زو_فاستيركن_فاستير_RCNN": "ncnn.model_zoo.fasterrcnn.Faster_RCNN",
    "نكن_موديل_زو_فاستيركن_فاستير_RCNN_نمس_مرتب_بوكسيس": "ncnn.model_zoo.fasterrcnn.Faster_RCNN.nms_sorted_bboxes",
    "نكن_موديل_زو_موبيلينيتسد_موبيل_نيت_SSD": "ncnn.model_zoo.mobilenetssd.MobileNet_SSD",
    "نكن_موديل_زو_موبيلينيتف_2_سدليت_موبيل_نيت_V_2_SSD_ليت": "ncnn.model_zoo.mobilenetv2ssdlite.MobileNetV2_SSDLite",
    "نكن_موديل_زو_موبيلينيتف_2_سدليت_نوب": "ncnn.model_zoo.mobilenetv2ssdlite.Noop",
    "نكن_موديل_زو_موبيلينيتف_2_سدليت_نوب_لير_كريتور": "ncnn.model_zoo.mobilenetv2ssdlite.Noop_layer_creator",
    "نكن_موديل_زو_موبيلينيتف_3_سدليت_قيّد": "ncnn.model_zoo.mobilenetv3ssdlite.clamp",
    "نكن_موديل_زو_موبيلينيتف_3_سدليت_موبيل_نيت_V_3_SSD_ليت": "ncnn.model_zoo.mobilenetv3ssdlite.MobileNetV3_SSDLite",
    "نكن_موديل_زو_موديل_زو_جلب_موديل": "ncnn.model_zoo.model_zoo.get_model",
    "نكن_موديل_زو_موديل_زو_جلب_موديل_قائمة": "ncnn.model_zoo.model_zoo.get_model_list",
    "نكن_موديل_زو_موديل_ستور_بورج": "ncnn.model_zoo.model_store.purge",
    "نكن_موديل_زو_موديل_ستور_جلب_موديل_ملف": "ncnn.model_zoo.model_store.get_model_file",
    "نكن_موديل_زو_موديل_ستور_شورت_هاش": "ncnn.model_zoo.model_store.short_hash",
    "نكن_موديل_زو_موديل_ستور_ميرج_ملف": "ncnn.model_zoo.model_store.merge_file",
    "نكن_موديل_زو_نانوديت_نانو_ديت": "ncnn.model_zoo.nanodet.NanoDet",
    "نكن_موديل_زو_يولاكت_يولاكت": "ncnn.model_zoo.yolact.Yolact",
    "نكن_موديل_زو_يولاكت_يولاكت_ديتيكت": "ncnn.model_zoo.yolact.Yolact.detect",
    "نكن_موديل_زو_يولاكت_يولاكت_ديكود": "ncnn.model_zoo.yolact.Yolact.decode",
    "نكن_موديل_زو_يولاكت_يولاكت_ماك_بريورس": "ncnn.model_zoo.yolact.Yolact.make_priors",
    "نكن_موديل_زو_يولوف_2_موبيل_نيت_يولو_V_2": "ncnn.model_zoo.yolov2.MobileNet_YoloV2",
    "نكن_موديل_زو_يولوف_3_موبيل_نيت_V_2_يولو_V_3": "ncnn.model_zoo.yolov3.MobileNetV2_YoloV3",
    "نكن_موديل_زو_يولوف_4_يولو_V_4": "ncnn.model_zoo.yolov4.YoloV4",
    "نكن_موديل_زو_يولوف_4_يولو_V_4_أساس": "ncnn.model_zoo.yolov4.YoloV4_Base",
    "نكن_موديل_زو_يولوف_4_يولو_V_4_تيني": "ncnn.model_zoo.yolov4.YoloV4_Tiny",
    "نكن_موديل_زو_يولوف_5_يولو_V_5_س": "ncnn.model_zoo.yolov5.YoloV5s",
    "نكن_موديل_زو_يولوف_5_يولو_V_5_س_نون_أقصى_سوبريسيون": "ncnn.model_zoo.yolov5.YoloV5s.non_max_suppression",
    "نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس": "ncnn.model_zoo.yolov5.YoloV5Focus",
    "نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس_فوروارد": "ncnn.model_zoo.yolov5.YoloV5Focus.forward",
    "نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس_لير_ديستروير": "ncnn.model_zoo.yolov5.YoloV5Focus_layer_destroyer",
    "نكن_موديل_زو_يولوف_5_يولو_V_5_فوكوس_لير_كريتور": "ncnn.model_zoo.yolov5.YoloV5Focus_layer_creator",
    "نكن_موديل_زو_يولوف_7_IOU": "ncnn.model_zoo.yolov7.IOU",
    "نكن_موديل_زو_يولوف_7_NMS": "ncnn.model_zoo.yolov7.NMS",
    "نكن_موديل_زو_يولوف_7_سيجمويد": "ncnn.model_zoo.yolov7.sigmoid",
    "نكن_موديل_زو_يولوف_7_كالك_تقاطع": "ncnn.model_zoo.yolov7.calcIntersection",
    "نكن_موديل_زو_يولوف_7_كالك_وفيرلاب": "ncnn.model_zoo.yolov7.calcOverlap",
    "نكن_موديل_زو_يولوف_7_يولو_V_7_أساس": "ncnn.model_zoo.yolov7.YoloV7_Base",
    "نكن_موديل_زو_يولوف_7_يولو_V_7_تيني": "ncnn.model_zoo.yolov7.YoloV7_Tiny",
    "نكن_موديل_زو_يولوف_8_يولو_V_8_س": "ncnn.model_zoo.yolov8.YoloV8s",
    "نكن_موديل_زو_يولوف_8_يولو_V_8_س_نون_أقصى_سوبريسيون": "ncnn.model_zoo.yolov8.YoloV8s.non_max_suppression",
    "نكن_نكن_الوكاتور": "ncnn.ncnn.Allocator",
    "نكن_نكن_بارام_قاموس": "ncnn.ncnn.ParamDict",
    "نكن_نكن_بارام_قاموس_جلب": "ncnn.ncnn.ParamDict.get",
    "نكن_نكن_بارام_قاموس_ضبط": "ncnn.ncnn.ParamDict.set",
    "نكن_نكن_بارام_قاموس_نوع": "ncnn.ncnn.ParamDict.type",
    "نكن_نكن_بلوب": "ncnn.ncnn.Blob",
    "نكن_نكن_بوردير_نوع": "ncnn.ncnn.BorderType",
    "نكن_نكن_بول_الوكاتور": "ncnn.ncnn.PoolAllocator",
    "نكن_نكن_بول_الوكاتور_امسح": "ncnn.ncnn.PoolAllocator.clear",
    "نكن_نكن_بول_الوكاتور_ضبط_حجم_كومبار_راتيو": "ncnn.ncnn.PoolAllocator.set_size_compare_ratio",
    "نكن_نكن_بول_الوكاتور_فاست_فري": "ncnn.ncnn.PoolAllocator.fastFree",
    "نكن_نكن_بول_الوكاتور_فاست_مالوك": "ncnn.ncnn.PoolAllocator.fastMalloc",
    "نكن_نكن_بيانات_ريدير": "ncnn.ncnn.DataReader",
    "نكن_نكن_بيانات_ريدير_اقرأ": "ncnn.ncnn.DataReader.read",
    "نكن_نكن_بيانات_ريدير_سكان": "ncnn.ncnn.DataReader.scan",
    "نكن_نكن_بيانات_ريدير_فروم_يمبتي": "ncnn.ncnn.DataReaderFromEmpty",
    "نكن_نكن_بيانات_ريدير_فروم_يمبتي_اقرأ": "ncnn.ncnn.DataReaderFromEmpty.read",
    "نكن_نكن_بيانات_ريدير_فروم_يمبتي_سكان": "ncnn.ncnn.DataReaderFromEmpty.scan",
    "نكن_نكن_جبو_معلومات": "ncnn.ncnn.GpuInfo",
    "نكن_نكن_جبو_معلومات_ابي_فيرسيون": "ncnn.ncnn.GpuInfo.api_version",
    "نكن_نكن_جبو_معلومات_بيبيلين_ذاكرة_مؤقتة_ويد": "ncnn.ncnn.GpuInfo.pipeline_cache_uuid",
    "نكن_نكن_جبو_معلومات_دريفير_فيرسيون": "ncnn.ncnn.GpuInfo.driver_version",
    "نكن_نكن_جبو_معلومات_ديفيك_اسم": "ncnn.ncnn.GpuInfo.device_name",
    "نكن_نكن_جبو_معلومات_ديفيك_يد": "ncnn.ncnn.GpuInfo.device_id",
    "نكن_نكن_جبو_معلومات_فيندور_يد": "ncnn.ncnn.GpuInfo.vendor_id",
    "نكن_نكن_جبو_معلومات_نوع": "ncnn.ncnn.GpuInfo.type",
    "نكن_نكن_خيار": "ncnn.ncnn.Option",
    "نكن_نكن_فك_الوكاتور": "ncnn.ncnn.VkAllocator",
    "نكن_نكن_فك_بلوب_الوكاتور": "ncnn.ncnn.VkBlobAllocator",
    "نكن_نكن_فك_بلوب_الوكاتور_امسح": "ncnn.ncnn.VkBlobAllocator.clear",
    "نكن_نكن_فك_بلوب_الوكاتور_فاست_فري": "ncnn.ncnn.VkBlobAllocator.fastFree",
    "نكن_نكن_فك_بلوب_الوكاتور_فاست_مالوك": "ncnn.ncnn.VkBlobAllocator.fastMalloc",
    "نكن_نكن_فك_بوفير_ميموري": "ncnn.ncnn.VkBufferMemory",
    "نكن_نكن_فك_ستاجينج_الوكاتور": "ncnn.ncnn.VkStagingAllocator",
    "نكن_نكن_فك_ستاجينج_الوكاتور_امسح": "ncnn.ncnn.VkStagingAllocator.clear",
    "نكن_نكن_فك_ستاجينج_الوكاتور_ضبط_حجم_كومبار_راتيو": "ncnn.ncnn.VkStagingAllocator.set_size_compare_ratio",
    "نكن_نكن_فك_ستاجينج_الوكاتور_فاست_فري": "ncnn.ncnn.VkStagingAllocator.fastFree",
    "نكن_نكن_فك_ستاجينج_الوكاتور_فاست_مالوك": "ncnn.ncnn.VkStagingAllocator.fastMalloc",
    "نكن_نكن_فك_ويغت_الوكاتور": "ncnn.ncnn.VkWeightAllocator",
    "نكن_نكن_فك_ويغت_الوكاتور_امسح": "ncnn.ncnn.VkWeightAllocator.clear",
    "نكن_نكن_فك_ويغت_الوكاتور_فاست_فري": "ncnn.ncnn.VkWeightAllocator.fastFree",
    "نكن_نكن_فك_ويغت_الوكاتور_فاست_مالوك": "ncnn.ncnn.VkWeightAllocator.fastMalloc",
    "نكن_نكن_فك_ويغت_ستاجينج_الوكاتور": "ncnn.ncnn.VkWeightStagingAllocator",
    "نكن_نكن_فك_ويغت_ستاجينج_الوكاتور_فاست_فري": "ncnn.ncnn.VkWeightStagingAllocator.fastFree",
    "نكن_نكن_فك_ويغت_ستاجينج_الوكاتور_فاست_مالوك": "ncnn.ncnn.VkWeightStagingAllocator.fastMalloc",
    "نكن_نكن_فك_يماج_ميموري": "ncnn.ncnn.VkImageMemory",
    "نكن_نكن_فولكان_ديفيك": "ncnn.ncnn.VulkanDevice",
    "نكن_نكن_فولكان_ديفيك_اكوير_بلوب_الوكاتور": "ncnn.ncnn.VulkanDevice.acquire_blob_allocator",
    "نكن_نكن_فولكان_ديفيك_اكوير_ستاجينج_الوكاتور": "ncnn.ncnn.VulkanDevice.acquire_staging_allocator",
    "نكن_نكن_فولكان_ديفيك_جلب_هيب_بودجيت": "ncnn.ncnn.VulkanDevice.get_heap_budget",
    "نكن_نكن_فولكان_ديفيك_ريكليم_بلوب_الوكاتور": "ncnn.ncnn.VulkanDevice.reclaim_blob_allocator",
    "نكن_نكن_فولكان_ديفيك_ريكليم_ستاجينج_الوكاتور": "ncnn.ncnn.VulkanDevice.reclaim_staging_allocator",
    "نكن_نكن_فولكان_ديفيك_معلومات": "ncnn.ncnn.VulkanDevice.info",
    "نكن_نكن_لير": "ncnn.ncnn.Layer",
    "نكن_نكن_لير_إنشاء_بيبيلين": "ncnn.ncnn.Layer.create_pipeline",
    "نكن_نكن_لير_حمّل_بارام": "ncnn.ncnn.Layer.load_param",
    "نكن_نكن_لير_حمّل_موديل": "ncnn.ncnn.Layer.load_model",
    "نكن_نكن_لير_ديستروي_بيبيلين": "ncnn.ncnn.Layer.destroy_pipeline",
    "نكن_نكن_لير_فوروارد": "ncnn.ncnn.Layer.forward",
    "نكن_نكن_لير_فوروارد_ينبلاك": "ncnn.ncnn.Layer.forward_inplace",
    "نكن_نكن_مات": "ncnn.ncnn.Mat",
    "نكن_نكن_مات_إجمالي": "ncnn.ncnn.Mat.total",
    "نكن_نكن_مات_إنشاء": "ncnn.ncnn.Mat.create",
    "نكن_نكن_مات_إنشاء_ليك": "ncnn.ncnn.Mat.create_like",
    "نكن_نكن_مات_ادريف": "ncnn.ncnn.Mat.addref",
    "نكن_نكن_مات_باتش": "ncnn.ncnn.Mat.batch",
    "نكن_نكن_مات_تشانيل": "ncnn.ncnn.Mat.channel",
    "نكن_نكن_مات_تشانيل_مدى": "ncnn.ncnn.Mat.channel_range",
    "نكن_نكن_مات_ديبث": "ncnn.ncnn.Mat.depth",
    "نكن_نكن_مات_ديبث_مدى": "ncnn.ncnn.Mat.depth_range",
    "نكن_نكن_مات_رو": "ncnn.ncnn.Mat.row",
    "نكن_نكن_مات_رو_مدى": "ncnn.ncnn.Mat.row_range",
    "نكن_نكن_مات_ريشاب": "ncnn.ncnn.Mat.reshape",
    "نكن_نكن_مات_ريليس": "ncnn.ncnn.Mat.release",
    "نكن_نكن_مات_سوبستراكت_متوسط_نورماليز": "ncnn.ncnn.Mat.substract_mean_normalize",
    "نكن_نكن_مات_شاب": "ncnn.ncnn.Mat.shape",
    "نكن_نكن_مات_فروم_بيكسيلس": "ncnn.ncnn.Mat.from_pixels",
    "نكن_نكن_مات_فروم_بيكسيلس_روي": "ncnn.ncnn.Mat.from_pixels_roi",
    "نكن_نكن_مات_فروم_بيكسيلس_روي_ريسيز": "ncnn.ncnn.Mat.from_pixels_roi_resize",
    "نكن_نكن_مات_فروم_بيكسيلس_ريسيز": "ncnn.ncnn.Mat.from_pixels_resize",
    "نكن_نكن_مات_فيل": "ncnn.ncnn.Mat.fill",
    "نكن_نكن_مات_كلون": "ncnn.ncnn.Mat.clone",
    "نكن_نكن_مات_كلون_فروم": "ncnn.ncnn.Mat.clone_from",
    "نكن_نكن_مات_مدى": "ncnn.ncnn.Mat.range",
    "نكن_نكن_مات_نومبي": "ncnn.ncnn.Mat.numpy",
    "نكن_نكن_مات_يليمبيتس": "ncnn.ncnn.Mat.elembits",
    "نكن_نكن_مات_يمبتي": "ncnn.ncnn.Mat.empty",
    "نكن_نكن_موديل_بين": "ncnn.ncnn.ModelBin",
    "نكن_نكن_موديل_بين_حمّل": "ncnn.ncnn.ModelBin.load",
    "نكن_نكن_موديل_بين_فروم_بيانات_ريدير": "ncnn.ncnn.ModelBinFromDataReader",
    "نكن_نكن_موديل_بين_فروم_بيانات_ريدير_حمّل": "ncnn.ncnn.ModelBinFromDataReader.load",
    "نكن_نكن_موديل_بين_فروم_مات_اري": "ncnn.ncnn.ModelBinFromMatArray",
    "نكن_نكن_موديل_بين_فروم_مات_اري_حمّل": "ncnn.ncnn.ModelBinFromMatArray.load",
    "نكن_نكن_نيت": "ncnn.ncnn.Net",
    "نكن_نكن_نيت_إنشاء_يكستراكتور": "ncnn.ncnn.Net.create_extractor",
    "نكن_نكن_نيت_امسح": "ncnn.ncnn.Net.clear",
    "نكن_نكن_نيت_اوتبوت_ناميس": "ncnn.ncnn.Net.output_names",
    "نكن_نكن_نيت_اوتبوت_ينديكسيس": "ncnn.ncnn.Net.output_indexes",
    "نكن_نكن_نيت_بلوبس": "ncnn.ncnn.Net.blobs",
    "نكن_نكن_نيت_حمّل_بارام": "ncnn.ncnn.Net.load_param",
    "نكن_نكن_نيت_حمّل_بارام_بين": "ncnn.ncnn.Net.load_param_bin",
    "نكن_نكن_نيت_حمّل_بارام_ميم": "ncnn.ncnn.Net.load_param_mem",
    "نكن_نكن_نيت_حمّل_موديل": "ncnn.ncnn.Net.load_model",
    "نكن_نكن_نيت_حمّل_موديل_ميم": "ncnn.ncnn.Net.load_model_mem",
    "نكن_نكن_نيت_ريجيستير_كوستوم_لير": "ncnn.ncnn.Net.register_custom_layer",
    "نكن_نكن_نيت_ضبط_فولكان_ديفيك": "ncnn.ncnn.Net.set_vulkan_device",
    "نكن_نكن_نيت_فولكان_ديفيك": "ncnn.ncnn.Net.vulkan_device",
    "نكن_نكن_نيت_ليرس": "ncnn.ncnn.Net.layers",
    "نكن_نكن_نيت_ينبوت_ناميس": "ncnn.ncnn.Net.input_names",
    "نكن_نكن_نيت_ينبوت_ينديكسيس": "ncnn.ncnn.Net.input_indexes",
    "نكن_نكن_ونلوكيد_بول_الوكاتور": "ncnn.ncnn.UnlockedPoolAllocator",
    "نكن_نكن_ونلوكيد_بول_الوكاتور_امسح": "ncnn.ncnn.UnlockedPoolAllocator.clear",
    "نكن_نكن_ونلوكيد_بول_الوكاتور_ضبط_حجم_كومبار_راتيو": "ncnn.ncnn.UnlockedPoolAllocator.set_size_compare_ratio",
    "نكن_نكن_ونلوكيد_بول_الوكاتور_فاست_فري": "ncnn.ncnn.UnlockedPoolAllocator.fastFree",
    "نكن_نكن_ونلوكيد_بول_الوكاتور_فاست_مالوك": "ncnn.ncnn.UnlockedPoolAllocator.fastMalloc",
    "نكن_نكن_يكستراكتور": "ncnn.ncnn.Extractor",
    "نكن_نكن_يكستراكتور_امسح": "ncnn.ncnn.Extractor.clear",
    "نكن_نكن_يكستراكتور_ضبط_بلوب_الوكاتور": "ncnn.ncnn.Extractor.set_blob_allocator",
    "نكن_نكن_يكستراكتور_ضبط_كفكاتش_أقصى_سيقلين_هينت": "ncnn.ncnn.Extractor.set_kvcache_max_seqlen_hint",
    "نكن_نكن_يكستراكتور_ضبط_كفكاتش_الوكاتور": "ncnn.ncnn.Extractor.set_kvcache_allocator",
    "نكن_نكن_يكستراكتور_ضبط_ليغت_نمط": "ncnn.ncnn.Extractor.set_light_mode",
    "نكن_نكن_يكستراكتور_ضبط_وركسباك_الوكاتور": "ncnn.ncnn.Extractor.set_workspace_allocator",
    "نكن_نكن_يكستراكتور_يكستراكت": "ncnn.ncnn.Extractor.extract",
    "نكن_نكن_يكستراكتور_ينبوت": "ncnn.ncnn.Extractor.input",
    "نكن_وتيلس_فونكتيونال_اري_من": "ncnn.utils.functional.area_of",
    "نكن_وتيلس_فونكتيونال_سوفتماكس": "ncnn.utils.functional.softmax",
    "نكن_وتيلس_فونكتيونال_سيجمويد": "ncnn.utils.functional.sigmoid",
    "نكن_وتيلس_فونكتيونال_كسيكسي_2_كسيوه": "ncnn.utils.functional.xyxy2xywh",
    "نكن_وتيلس_فونكتيونال_كسيوه_2_كسيكسي": "ncnn.utils.functional.xywh2xyxy",
    "نكن_وتيلس_فونكتيونال_ماك_جريد": "ncnn.utils.functional.make_grid",
    "نكن_وتيلس_فونكتيونال_نمس": "ncnn.utils.functional.nms",
    "نكن_وتيلس_فونكتيونال_ياو_من": "ncnn.utils.functional.iou_of",
    "نكن_وتيلس_فيسوال_برينت_توبك": "ncnn.utils.visual.print_topk",
    "نكن_وتيلس_فيسوال_دراو_بوس": "ncnn.utils.visual.draw_pose",
    "نكن_وتيلس_فيسوال_دراو_ديتيكتيون_وبجيكتس": "ncnn.utils.visual.draw_detection_objects",
    "نكن_وتيلس_فيسوال_دراو_فاسيوبجيكتس": "ncnn.utils.visual.draw_faceobjects",
    "نكن_وتيلس_وبجيكتس_بوينت": "ncnn.utils.objects.Point",
    "نكن_وتيلس_وبجيكتس_ديتيكت_وبجيكت": "ncnn.utils.objects.Detect_Object",
    "نكن_وتيلس_وبجيكتس_ريكت": "ncnn.utils.objects.Rect",
    "نكن_وتيلس_وبجيكتس_ريكت_اري": "ncnn.utils.objects.Rect.area",
    "نكن_وتيلس_وبجيكتس_ريكت_تقاطع_اري": "ncnn.utils.objects.Rect.intersection_area",
    "نكن_وتيلس_وبجيكتس_فاك_وبجيكت": "ncnn.utils.objects.Face_Object",
    "نكن_وتيلس_وبجيكتس_مفتاح_بوينت": "ncnn.utils.objects.KeyPoint",
}

NCNN_CONSTS = {
}

IMPORT_MODULES = ['ncnn', 'ncnn.model_zoo.fasterrcnn', 'ncnn.model_zoo.mobilenetssd', 'ncnn.model_zoo.mobilenetv2ssdlite', 'ncnn.model_zoo.mobilenetv3ssdlite', 'ncnn.model_zoo.model_store', 'ncnn.model_zoo.model_zoo', 'ncnn.model_zoo.nanodet', 'ncnn.model_zoo.peleenetssd', 'ncnn.model_zoo.retinaface', 'ncnn.model_zoo.rfcn', 'ncnn.model_zoo.shufflenetv2', 'ncnn.model_zoo.simplepose', 'ncnn.model_zoo.squeezenet', 'ncnn.model_zoo.squeezenetssd', 'ncnn.model_zoo.yolact', 'ncnn.model_zoo.yolov2', 'ncnn.model_zoo.yolov3', 'ncnn.model_zoo.yolov4', 'ncnn.model_zoo.yolov5', 'ncnn.model_zoo.yolov7', 'ncnn.model_zoo.yolov8', 'ncnn.ncnn', 'ncnn.utils.download', 'ncnn.utils.functional', 'ncnn.utils.objects', 'ncnn.utils.visual']
IMPORT_CHECK = r"(?<![\w.])(?:ncnn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NCNN_HELP = [
    "# ncnn - مكتبة ncnn للغة APL",
]

_NCNN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ncnn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NCNN_CONSTS:
        return NCNN_CONSTS[word]
    if word in NCNN_FUNCS:
        return NCNN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NCNN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NCNN_TOKEN.sub(_ncnn_replace, text)

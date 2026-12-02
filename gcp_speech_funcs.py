"""مولّد تلقائياً — مكتبة gcp_speech لـ APL.

التعرف على الكلام.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google.cloud.speech_v1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GCP_SPEECH_FUNCS = {
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_ريساورك_ترانسكريبت_نورماليزاتيون": "google.cloud.speech_v1.types.resource.TranscriptNormalization",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_ريساورك_سبيتش_ادابتاتيون": "google.cloud.speech_v1.types.resource.SpeechAdaptation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_ريساورك_فراس_ضبط": "google.cloud.speech_v1.types.resource.PhraseSet",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_ريساورك_كوستوم_كلاس": "google.cloud.speech_v1.types.resource.CustomClass",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_إنشاء_فراس_ضبط_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.CreatePhraseSetRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_إنشاء_كوستوم_كلاس_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.CreateCustomClassRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_احذف_فراس_ضبط_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.DeletePhraseSetRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_احذف_كوستوم_كلاس_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.DeleteCustomClassRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_جلب_فراس_ضبط_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.GetPhraseSetRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_جلب_كوستوم_كلاس_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.GetCustomClassRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_حدّث_فراس_ضبط_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.UpdatePhraseSetRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_حدّث_كوستوم_كلاس_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.UpdateCustomClassRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_قائمة_فراس_ضبط_ريسبونس": "google.cloud.speech_v1.types.cloud_speech_adaptation.ListPhraseSetResponse",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_قائمة_فراس_ضبط_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.ListPhraseSetRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_قائمة_كوستوم_كلاسيس_ريسبونس": "google.cloud.speech_v1.types.cloud_speech_adaptation.ListCustomClassesResponse",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ادابتاتيون_قائمة_كوستوم_كلاسيس_ريكويست": "google.cloud.speech_v1.types.cloud_speech_adaptation.ListCustomClassesRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ترانسكريبت_اوتبوت_إعداد": "google.cloud.speech_v1.types.cloud_speech.TranscriptOutputConfig",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ريكوجنيتيون_إعداد": "google.cloud.speech_v1.types.cloud_speech.RecognitionConfig",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ريكوجنيتيون_اوديو": "google.cloud.speech_v1.types.cloud_speech.RecognitionAudio",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ريكوجنيتيون_ميتاداتا": "google.cloud.speech_v1.types.cloud_speech.RecognitionMetadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ريكوجنيز_ريسبونس": "google.cloud.speech_v1.types.cloud_speech.RecognizeResponse",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ريكوجنيز_ريكويست": "google.cloud.speech_v1.types.cloud_speech.RecognizeRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_سبيتش_ادابتاتيون_معلومات": "google.cloud.speech_v1.types.cloud_speech.SpeechAdaptationInfo",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_سبيتش_ريكوجنيتيون_التيرناتيف": "google.cloud.speech_v1.types.cloud_speech.SpeechRecognitionAlternative",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_سبيتش_ريكوجنيتيون_نتيجة": "google.cloud.speech_v1.types.cloud_speech.SpeechRecognitionResult",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_سبيتش_كونتيكست": "google.cloud.speech_v1.types.cloud_speech.SpeechContext",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_سبيكير_دياريزاتيون_إعداد": "google.cloud.speech_v1.types.cloud_speech.SpeakerDiarizationConfig",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ستريمينج_ريكوجنيتيون_إعداد": "google.cloud.speech_v1.types.cloud_speech.StreamingRecognitionConfig",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ستريمينج_ريكوجنيتيون_نتيجة": "google.cloud.speech_v1.types.cloud_speech.StreamingRecognitionResult",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ستريمينج_ريكوجنيز_ريسبونس": "google.cloud.speech_v1.types.cloud_speech.StreamingRecognizeResponse",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_ستريمينج_ريكوجنيز_ريكويست": "google.cloud.speech_v1.types.cloud_speech.StreamingRecognizeRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_كلمة_معلومات": "google.cloud.speech_v1.types.cloud_speech.WordInfo",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_لونج_رونينج_ريكوجنيز_ريسبونس": "google.cloud.speech_v1.types.cloud_speech.LongRunningRecognizeResponse",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_لونج_رونينج_ريكوجنيز_ريكويست": "google.cloud.speech_v1.types.cloud_speech.LongRunningRecognizeRequest",
    "جوجل_كلام_كلاود_سبيتش_ف_1_أنواع_كلاود_سبيتش_لونج_رونينج_ريكوجنيز_ميتاداتا": "google.cloud.speech_v1.types.cloud_speech.LongRunningRecognizeMetadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سبيتش_كلينت": "google.cloud.speech_v1.SpeechClient",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_إنشاء_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.create_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_إنشاء_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.create_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_احذف_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.delete_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_احذف_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.delete_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_فراس_ضبط_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_phrase_set_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_كوستوم_كلاس_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_custom_class_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_كومون_بروجيكت_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_common_project_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_كومون_بيلينج_اكاونت_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_common_billing_account_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_كومون_فولدير_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_common_folder_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_كومون_لوكاتيون_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_common_location_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_بارس_كومون_ورجانيزاتيون_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.parse_common_organization_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_جلب_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.get_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_جلب_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.get_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_جلب_متلس_يندبوينت_اند_سيرت_ساورك": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.get_mtls_endpoint_and_cert_source",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_جلب_وبيراتيون": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_حدّث_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.update_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_حدّث_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.update_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_فراس_ضبط_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.phrase_set_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_فروم_سيرفيك_اكاونت_معلومات": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.from_service_account_info",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.from_service_account_file",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_قائمة_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.list_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_قائمة_كوستوم_كلاسيس": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.list_custom_classes",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_كوستوم_كلاس_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.custom_class_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_كومون_بروجيكت_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.common_project_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_كومون_بيلينج_اكاونت_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.common_billing_account_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_كومون_فولدير_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.common_folder_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_كومون_لوكاتيون_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.common_location_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_كومون_ورجانيزاتيون_مسار": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.common_organization_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_باجيرس_قائمة_فراس_ضبط_اسينك_باجير": "google.cloud.speech_v1.services.adaptation.pagers.ListPhraseSetAsyncPager",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_باجيرس_قائمة_فراس_ضبط_باجير": "google.cloud.speech_v1.services.adaptation.pagers.ListPhraseSetPager",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_باجيرس_قائمة_كوستوم_كلاسيس_اسينك_باجير": "google.cloud.speech_v1.services.adaptation.pagers.ListCustomClassesAsyncPager",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_باجيرس_قائمة_كوستوم_كلاسيس_باجير": "google.cloud.speech_v1.services.adaptation.pagers.ListCustomClassesPager",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_أساس_ادابتاتيون_ترانسبورت": "google.cloud.speech_v1.services.adaptation.transports.base.AdaptationTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_أساس_ادابتاتيون_ترانسبورت_أغلق": "google.cloud.speech_v1.services.adaptation.transports.base.AdaptationTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_ادابتاتيون_جربك_ترانسبورت": "google.cloud.speech_v1.services.adaptation.transports.grpc.AdaptationGrpcTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_ادابتاتيون_جربك_ترانسبورت_أغلق": "google.cloud.speech_v1.services.adaptation.transports.grpc.AdaptationGrpcTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_ادابتاتيون_جربك_ترانسبورت_إنشاء_تشانيل": "google.cloud.speech_v1.services.adaptation.transports.grpc.AdaptationGrpcTransport.create_channel",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_اسينسيو_ادابتاتيون_جربك_اسينك_IO_ترانسبورت": "google.cloud.speech_v1.services.adaptation.transports.grpc_asyncio.AdaptationGrpcAsyncIOTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_اسينسيو_ادابتاتيون_جربك_اسينك_IO_ترانسبورت_أغلق": "google.cloud.speech_v1.services.adaptation.transports.grpc_asyncio.AdaptationGrpcAsyncIOTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_اسينسيو_ادابتاتيون_جربك_اسينك_IO_ترانسبورت_إنشاء_تشانيل": "google.cloud.speech_v1.services.adaptation.transports.grpc_asyncio.AdaptationGrpcAsyncIOTransport.create_channel",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ترانسبورت": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ترانسبورت_أغلق": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ستوب": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestStub",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_إنشاء_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_create_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_إنشاء_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_create_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_احذف_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_delete_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_احذف_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_delete_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_جلب_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_get_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_جلب_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_get_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_جلب_وبيراتيون": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_حدّث_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_update_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_حدّث_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_update_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_قائمة_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_list_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_قائمة_كوستوم_كلاسيس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_list_custom_classes",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بر_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.pre_list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_إنشاء_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_create_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_إنشاء_فراس_ضبط_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_create_phrase_set_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_إنشاء_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_create_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_إنشاء_كوستوم_كلاس_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_create_custom_class_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_جلب_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_get_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_جلب_فراس_ضبط_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_get_phrase_set_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_جلب_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_get_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_جلب_كوستوم_كلاس_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_get_custom_class_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_جلب_وبيراتيون": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_حدّث_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_update_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_حدّث_فراس_ضبط_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_update_phrase_set_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_حدّث_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_update_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_حدّث_كوستوم_كلاس_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_update_custom_class_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_قائمة_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_list_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_قائمة_فراس_ضبط_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_list_phrase_set_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_قائمة_كوستوم_كلاسيس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_list_custom_classes",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_قائمة_كوستوم_كلاسيس_ويث_ميتاداتا": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_list_custom_classes_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_ادابتاتيون_ريست_ينتيرسيبتور_بوست_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.adaptation.transports.rest.AdaptationRestInterceptor.post_list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_إنشاء_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.create_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_إنشاء_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.create_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_احذف_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.delete_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_احذف_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.delete_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_جلب_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.get_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_جلب_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.get_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_جلب_متلس_يندبوينت_اند_سيرت_ساورك": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.get_mtls_endpoint_and_cert_source",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_جلب_وبيراتيون": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_حدّث_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.update_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_حدّث_كوستوم_كلاس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.update_custom_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_فروم_سيرفيك_اكاونت_معلومات": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.from_service_account_info",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.from_service_account_file",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_قائمة_فراس_ضبط": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.list_phrase_set",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_قائمة_كوستوم_كلاسيس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.list_custom_classes",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_ميتا": "google.cloud.speech_v1.services.adaptation.client.AdaptationClientMeta",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_ميتا_جلب_ترانسبورت_كلاس": "google.cloud.speech_v1.services.adaptation.client.AdaptationClientMeta.get_transport_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_فراس_ضبط_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_phrase_set_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_كوستوم_كلاس_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_custom_class_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_كومون_بروجيكت_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_common_project_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_كومون_بيلينج_اكاونت_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_common_billing_account_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_كومون_فولدير_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_common_folder_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_كومون_لوكاتيون_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_common_location_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_بارس_كومون_ورجانيزاتيون_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.parse_common_organization_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_جلب_متلس_يندبوينت_اند_سيرت_ساورك": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.get_mtls_endpoint_and_cert_source",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_جلب_وبيراتيون": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_ريكوجنيز": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_ستريمينج_ريكوجنيز": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.streaming_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_فراس_ضبط_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.phrase_set_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_فروم_سيرفيك_اكاونت_معلومات": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.from_service_account_info",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.from_service_account_file",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_كوستوم_كلاس_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.custom_class_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_كومون_بروجيكت_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.common_project_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_كومون_بيلينج_اكاونت_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.common_billing_account_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_كومون_فولدير_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.common_folder_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_كومون_لوكاتيون_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.common_location_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_كومون_ورجانيزاتيون_مسار": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.common_organization_path",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_لونج_رونينج_ريكوجنيز": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.long_running_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_أساس_سبيتش_ترانسبورت": "google.cloud.speech_v1.services.speech.transports.base.SpeechTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_أساس_سبيتش_ترانسبورت_أغلق": "google.cloud.speech_v1.services.speech.transports.base.SpeechTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_اسينسيو_سبيتش_جربك_اسينك_IO_ترانسبورت": "google.cloud.speech_v1.services.speech.transports.grpc_asyncio.SpeechGrpcAsyncIOTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_اسينسيو_سبيتش_جربك_اسينك_IO_ترانسبورت_أغلق": "google.cloud.speech_v1.services.speech.transports.grpc_asyncio.SpeechGrpcAsyncIOTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_اسينسيو_سبيتش_جربك_اسينك_IO_ترانسبورت_إنشاء_تشانيل": "google.cloud.speech_v1.services.speech.transports.grpc_asyncio.SpeechGrpcAsyncIOTransport.create_channel",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_سبيتش_جربك_ترانسبورت": "google.cloud.speech_v1.services.speech.transports.grpc.SpeechGrpcTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_سبيتش_جربك_ترانسبورت_أغلق": "google.cloud.speech_v1.services.speech.transports.grpc.SpeechGrpcTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_سبيتش_جربك_ترانسبورت_إنشاء_تشانيل": "google.cloud.speech_v1.services.speech.transports.grpc.SpeechGrpcTransport.create_channel",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ترانسبورت": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestTransport",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ترانسبورت_أغلق": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestTransport.close",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ستوب": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestStub",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بر_جلب_وبيراتيون": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.pre_get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بر_ريكوجنيز": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.pre_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بر_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.pre_list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بر_لونج_رونينج_ريكوجنيز": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.pre_long_running_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بوست_جلب_وبيراتيون": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.post_get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بوست_ريكوجنيز": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.post_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بوست_ريكوجنيز_ويث_ميتاداتا": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.post_recognize_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بوست_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.post_list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بوست_لونج_رونينج_ريكوجنيز": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.post_long_running_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_سبيتش_ريست_ينتيرسيبتور_بوست_لونج_رونينج_ريكوجنيز_ويث_ميتاداتا": "google.cloud.speech_v1.services.speech.transports.rest.SpeechRestInterceptor.post_long_running_recognize_with_metadata",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت": "google.cloud.speech_v1.services.speech.client.SpeechClient",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_جلب_متلس_يندبوينت_اند_سيرت_ساورك": "google.cloud.speech_v1.services.speech.client.SpeechClient.get_mtls_endpoint_and_cert_source",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_جلب_وبيراتيون": "google.cloud.speech_v1.services.speech.client.SpeechClient.get_operation",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_ريكوجنيز": "google.cloud.speech_v1.services.speech.client.SpeechClient.recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_ستريمينج_ريكوجنيز": "google.cloud.speech_v1.services.speech.client.SpeechClient.streaming_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_فروم_سيرفيك_اكاونت_معلومات": "google.cloud.speech_v1.services.speech.client.SpeechClient.from_service_account_info",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.speech_v1.services.speech.client.SpeechClient.from_service_account_file",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_قائمة_وبيراتيونس": "google.cloud.speech_v1.services.speech.client.SpeechClient.list_operations",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_لونج_رونينج_ريكوجنيز": "google.cloud.speech_v1.services.speech.client.SpeechClient.long_running_recognize",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_ميتا": "google.cloud.speech_v1.services.speech.client.SpeechClientMeta",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_ميتا_جلب_ترانسبورت_كلاس": "google.cloud.speech_v1.services.speech.client.SpeechClientMeta.get_transport_class",
    "جوجل_كلام_كلاود_سبيتش_ف_1_هيلبيرس_سبيتش_هيلبيرس": "google.cloud.speech_v1.helpers.SpeechHelpers",
    "جوجل_كلام_كلاود_سبيتش_ف_1_هيلبيرس_سبيتش_هيلبيرس_ستريمينج_ريكوجنيز": "google.cloud.speech_v1.helpers.SpeechHelpers.streaming_recognize",
}

GCP_SPEECH_CONSTS = {
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_افتراضي_MTLS_يندبوينت": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.DEFAULT_MTLS_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_ادابتاتيون_اسينك_كلينت_افتراضي_يندبوينت": "google.cloud.speech_v1.services.adaptation.async_client.AdaptationAsyncClient.DEFAULT_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_اسينك_كلينت_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.adaptation.async_client.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_أساس_ادابتاتيون_ترانسبورت_افتراضي_HOST": "google.cloud.speech_v1.services.adaptation.transports.base.AdaptationTransport.DEFAULT_HOST",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_اسينسيو_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.adaptation.transports.grpc_asyncio.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_جربك_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.adaptation.transports.grpc.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_ترانسبورتس_ريست_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.adaptation.transports.rest.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_افتراضي_MTLS_يندبوينت": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.DEFAULT_MTLS_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_ادابتاتيون_كلينت_افتراضي_يندبوينت": "google.cloud.speech_v1.services.adaptation.client.AdaptationClient.DEFAULT_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_ادابتاتيون_كلينت_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.adaptation.client.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_افتراضي_MTLS_يندبوينت": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.DEFAULT_MTLS_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_سبيتش_اسينك_كلينت_افتراضي_يندبوينت": "google.cloud.speech_v1.services.speech.async_client.SpeechAsyncClient.DEFAULT_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_اسينك_كلينت_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.speech.async_client.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_أساس_سبيتش_ترانسبورت_افتراضي_HOST": "google.cloud.speech_v1.services.speech.transports.base.SpeechTransport.DEFAULT_HOST",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_اسينسيو_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.speech.transports.grpc_asyncio.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_جربك_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.speech.transports.grpc.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_ترانسبورتس_ريست_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.speech.transports.rest.CLIENT_LOGGING_SUPPORTED",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_افتراضي_MTLS_يندبوينت": "google.cloud.speech_v1.services.speech.client.SpeechClient.DEFAULT_MTLS_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_سبيتش_كلينت_افتراضي_يندبوينت": "google.cloud.speech_v1.services.speech.client.SpeechClient.DEFAULT_ENDPOINT",
    "جوجل_كلام_كلاود_سبيتش_ف_1_سيرفيسيس_سبيتش_كلينت_كلينت_تسجيل_سوبورتيد": "google.cloud.speech_v1.services.speech.client.CLIENT_LOGGING_SUPPORTED",
}

IMPORT_MODULES = ['google.cloud.speech_v1', 'google.cloud.speech_v1.helpers', 'google.cloud.speech_v1.services.adaptation.async_client', 'google.cloud.speech_v1.services.adaptation.client', 'google.cloud.speech_v1.services.adaptation.pagers', 'google.cloud.speech_v1.services.adaptation.transports.base', 'google.cloud.speech_v1.services.adaptation.transports.grpc', 'google.cloud.speech_v1.services.adaptation.transports.grpc_asyncio', 'google.cloud.speech_v1.services.adaptation.transports.rest', 'google.cloud.speech_v1.services.speech.async_client', 'google.cloud.speech_v1.services.speech.client', 'google.cloud.speech_v1.services.speech.transports.base', 'google.cloud.speech_v1.services.speech.transports.grpc', 'google.cloud.speech_v1.services.speech.transports.grpc_asyncio', 'google.cloud.speech_v1.services.speech.transports.rest', 'google.cloud.speech_v1.types.cloud_speech', 'google.cloud.speech_v1.types.cloud_speech_adaptation', 'google.cloud.speech_v1.types.resource']
IMPORT_CHECK = r"(?<![\w.])(?:google.cloud.speech_v1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GCP_SPEECH_HELP = [
    "# gcp_speech - التعرف على الكلام",
]

_GCP_SPEECH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gcp_speech_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GCP_SPEECH_CONSTS:
        return GCP_SPEECH_CONSTS[word]
    if word in GCP_SPEECH_FUNCS:
        return GCP_SPEECH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GCP_SPEECH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GCP_SPEECH_TOKEN.sub(_gcp_speech_replace, text)

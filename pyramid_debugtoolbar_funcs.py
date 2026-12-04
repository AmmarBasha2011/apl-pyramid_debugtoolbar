"""مولّد تلقائياً — مكتبة pyramid_debugtoolbar لـ APL.

مكتبة pyramid_debugtoolbar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyramid_debugtoolbar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAMID_DEBUGTOOLBAR_FUNCS = {
    "بيراميد_ديبوجتولبار_بارس_سيتينجس": "pyramid_debugtoolbar.parse_settings",
    "بيراميد_ديبوجتولبار_بانيلس_بيرفورمانك_بيرفورمانك_ديبوج_بانيل": "pyramid_debugtoolbar.panels.performance.PerformanceDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_بيرفورمانك_بيرفورمانك_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.performance.PerformanceDebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_بيرفورمانك_بيرفورمانك_ديبوج_بانيل_وراب_هاندلير": "pyramid_debugtoolbar.panels.performance.PerformanceDebugPanel.wrap_handler",
    "بيراميد_ديبوجتولبار_بانيلس_بيرفورمانك_ينكلوديم": "pyramid_debugtoolbar.panels.performance.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_استثناء_ديبوج_عرض": "pyramid_debugtoolbar.panels.traceback.ExceptionDebugView",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_استثناء_ديبوج_عرض_استثناء": "pyramid_debugtoolbar.panels.traceback.ExceptionDebugView.exception",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_استثناء_ديبوج_عرض_ساورك": "pyramid_debugtoolbar.panels.traceback.ExceptionDebugView.source",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_استثناء_ديبوج_عرض_يكسيكوت": "pyramid_debugtoolbar.panels.traceback.ExceptionDebugView.execute",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_تراسيباك_بانيل": "pyramid_debugtoolbar.panels.traceback.TracebackPanel",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_تراسيباك_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.traceback.TracebackPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_تراسيباك_بانيل_ريندير_فارس": "pyramid_debugtoolbar.panels.traceback.TracebackPanel.render_vars",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_ينكلوديم": "pyramid_debugtoolbar.panels.traceback.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_توينس_توينس_ديبوج_بانيل": "pyramid_debugtoolbar.panels.tweens.TweensDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_توينس_توينس_ديبوج_بانيل_بوبولات": "pyramid_debugtoolbar.panels.tweens.TweensDebugPanel.populate",
    "بيراميد_ديبوجتولبار_بانيلس_توينس_توينس_ديبوج_بانيل_ريندير_فارس": "pyramid_debugtoolbar.panels.tweens.TweensDebugPanel.render_vars",
    "بيراميد_ديبوجتولبار_بانيلس_توينس_ينكلوديم": "pyramid_debugtoolbar.panels.tweens.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل": "pyramid_debugtoolbar.panels.DebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_بروسيس_بيفوريريندير": "pyramid_debugtoolbar.panels.DebugPanel.process_beforerender",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.DebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_بلوراليز": "pyramid_debugtoolbar.panels.DebugPanel.pluralize",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_بيانات": "pyramid_debugtoolbar.panels.DebugPanel.data",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_ريندير_فارس": "pyramid_debugtoolbar.panels.DebugPanel.render_vars",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_ريندير_كونتينت": "pyramid_debugtoolbar.panels.DebugPanel.render_content",
    "بيراميد_ديبوجتولبار_بانيلس_ديبوج_بانيل_وراب_هاندلير": "pyramid_debugtoolbar.panels.DebugPanel.wrap_handler",
    "بيراميد_ديبوجتولبار_بانيلس_راوتيس_راوتيس_ديبوج_بانيل": "pyramid_debugtoolbar.panels.routes.RoutesDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_راوتيس_راوتيس_ديبوج_بانيل_بوبولات": "pyramid_debugtoolbar.panels.routes.RoutesDebugPanel.populate",
    "بيراميد_ديبوجتولبار_بانيلس_راوتيس_ينكلوديم": "pyramid_debugtoolbar.panels.routes.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل": "pyramid_debugtoolbar.panels.request_vars.RequestVarsDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_ساف_كسول_اتريبوت": "pyramid_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.save_lazy_attribute",
    "بيراميد_ديبوجتولبار_بانيلس_ريكويست_فارس_يكستراكت_ريكويست_اتريبوتيس": "pyramid_debugtoolbar.panels.request_vars.extract_request_attributes",
    "بيراميد_ديبوجتولبار_بانيلس_ريكويست_فارس_ينستال_اتريبوت_ليستينير": "pyramid_debugtoolbar.panels.request_vars.install_attribute_listener",
    "بيراميد_ديبوجتولبار_بانيلس_ريكويست_فارس_ينكلوديم": "pyramid_debugtoolbar.panels.request_vars.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_رينديرينجس_رينديرينجس_ديبوج_بانيل": "pyramid_debugtoolbar.panels.renderings.RenderingsDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_رينديرينجس_رينديرينجس_ديبوج_بانيل_بروسيس_بيفوريريندير": "pyramid_debugtoolbar.panels.renderings.RenderingsDebugPanel.process_beforerender",
    "بيراميد_ديبوجتولبار_بانيلس_رينديرينجس_رينديرينجس_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.renderings.RenderingsDebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_رينديرينجس_ينكلوديم": "pyramid_debugtoolbar.panels.renderings.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQLA_ديبوج_بانيل": "pyramid_debugtoolbar.panels.sqla.SQLADebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQLA_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.sqla.SQLADebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQLA_ديبوج_بانيل_ريندير_فارس": "pyramid_debugtoolbar.panels.sqla.SQLADebugPanel.render_vars",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQLA_ديبوج_بانيل_ريندير_كونتينت": "pyramid_debugtoolbar.panels.sqla.SQLADebugPanel.render_content",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQL_التشيمي_عروض": "pyramid_debugtoolbar.panels.sqla.SQLAlchemyViews",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQL_التشيمي_عروض_جد_كويري": "pyramid_debugtoolbar.panels.sqla.SQLAlchemyViews.find_query",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQL_التشيمي_عروض_سقل_سيليكت": "pyramid_debugtoolbar.panels.sqla.SQLAlchemyViews.sql_select",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_SQL_التشيمي_عروض_سقل_يكسبلين": "pyramid_debugtoolbar.panels.sqla.SQLAlchemyViews.sql_explain",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_ينكلوديم": "pyramid_debugtoolbar.panels.sqla.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_سيتينجس_سيتينجس_ديبوج_بانيل": "pyramid_debugtoolbar.panels.settings.SettingsDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_سيتينجس_ينكلوديم": "pyramid_debugtoolbar.panels.settings.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_سيسيون_سيسيون_ديبوج_بانيل": "pyramid_debugtoolbar.panels.session.SessionDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_سيسيون_سيسيون_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.session.SessionDebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_سيسيون_سيسيون_ديبوج_بانيل_وراب_هاندلير": "pyramid_debugtoolbar.panels.session.SessionDebugPanel.wrap_handler",
    "بيراميد_ديبوجتولبار_بانيلس_سيسيون_نوت_ين_سيسيون": "pyramid_debugtoolbar.panels.session.NotInSession",
    "بيراميد_ديبوجتولبار_بانيلس_سيسيون_ينكلوديم": "pyramid_debugtoolbar.panels.session.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل": "pyramid_debugtoolbar.panels.versions.VersionDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل_جلب_بلاتفورم": "pyramid_debugtoolbar.panels.versions.VersionDebugPanel.get_platform",
    "بيراميد_ديبوجتولبار_بانيلس_فيرسيونس_ينكلوديم": "pyramid_debugtoolbar.panels.versions.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل": "pyramid_debugtoolbar.panels.logger.LoggingPanel",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.logger.LoggingPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_جلب_اند_احذف": "pyramid_debugtoolbar.panels.logger.LoggingPanel.get_and_delete",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_جلب_سجل_ليفيل_سوماري": "pyramid_debugtoolbar.panels.logger.LoggingPanel.get_log_level_summary",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_جلب_هيغيست_سجل_ليفيل": "pyramid_debugtoolbar.panels.logger.LoggingPanel.get_highest_log_level",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير": "pyramid_debugtoolbar.panels.logger.ThreadTrackingHandler",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير_امسح_ريكوردس": "pyramid_debugtoolbar.panels.logger.ThreadTrackingHandler.clear_records",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير_جلب_ريكوردس": "pyramid_debugtoolbar.panels.logger.ThreadTrackingHandler.get_records",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير_يميت": "pyramid_debugtoolbar.panels.logger.ThreadTrackingHandler.emit",
    "بيراميد_ديبوجتولبار_بانيلس_لوجير_ينكلوديم": "pyramid_debugtoolbar.panels.logger.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل": "pyramid_debugtoolbar.panels.headers.HeaderDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_بروسيس_ريسبونس": "pyramid_debugtoolbar.panels.headers.HeaderDebugPanel.process_response",
    "بيراميد_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_بروسيس_ريسبونس_ديفيريد": "pyramid_debugtoolbar.panels.headers.HeaderDebugPanel.process_response_deferred",
    "بيراميد_ديبوجتولبار_بانيلس_هيديرس_ينكلوديم": "pyramid_debugtoolbar.panels.headers.includeme",
    "بيراميد_ديبوجتولبار_بانيلس_ينتروسبيكتيون_نل_2_بر": "pyramid_debugtoolbar.panels.introspection.nl2br",
    "بيراميد_ديبوجتولبار_بانيلس_ينتروسبيكتيون_ينتروسبيكتيون_ديبوج_بانيل": "pyramid_debugtoolbar.panels.introspection.IntrospectionDebugPanel",
    "بيراميد_ديبوجتولبار_بانيلس_ينتروسبيكتيون_ينتروسبيكتيون_ديبوج_بانيل_ريندير_فارس": "pyramid_debugtoolbar.panels.introspection.IntrospectionDebugPanel.render_vars",
    "بيراميد_ديبوجتولبار_بانيلس_ينتروسبيكتيون_ينكلوديم": "pyramid_debugtoolbar.panels.introspection.includeme",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك": "pyramid_debugtoolbar.tbtools.Traceback",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_باست": "pyramid_debugtoolbar.tbtools.Traceback.paste",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_بلينتيكست": "pyramid_debugtoolbar.tbtools.Traceback.plaintext",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_جينيرات_بلينتيكست_تراسيباك": "pyramid_debugtoolbar.tbtools.Traceback.generate_plaintext_traceback",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_ريندير_سوماري": "pyramid_debugtoolbar.tbtools.Traceback.render_summary",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_ريندير_فول": "pyramid_debugtoolbar.tbtools.Traceback.render_full",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_سجل": "pyramid_debugtoolbar.tbtools.Traceback.log",
    "بيراميد_ديبوجتولبار_تبتولس_تراسيباك_صفّي_هيدين_فراميس": "pyramid_debugtoolbar.tbtools.Traceback.filter_hidden_frames",
    "بيراميد_ديبوجتولبار_تبتولس_جلب_تراسيباك": "pyramid_debugtoolbar.tbtools.get_traceback",
    "بيراميد_ديبوجتولبار_تبتولس_جلب_كورينت_تراسيباك": "pyramid_debugtoolbar.tbtools.get_current_traceback",
    "بيراميد_ديبوجتولبار_تبتولس_سطر": "pyramid_debugtoolbar.tbtools.Line",
    "بيراميد_ديبوجتولبار_تبتولس_سطر_ريندير": "pyramid_debugtoolbar.tbtools.Line.render",
    "بيراميد_ديبوجتولبار_تبتولس_فرام": "pyramid_debugtoolbar.tbtools.Frame",
    "بيراميد_ديبوجتولبار_تبتولس_فرام_جلب_انوتاتيد_أسطر": "pyramid_debugtoolbar.tbtools.Frame.get_annotated_lines",
    "بيراميد_ديبوجتولبار_تبتولس_فرام_ريندير": "pyramid_debugtoolbar.tbtools.Frame.render",
    "بيراميد_ديبوجتولبار_تبتولس_فرام_ريندير_ساورك": "pyramid_debugtoolbar.tbtools.Frame.render_source",
    "بيراميد_ديبوجتولبار_تبتولس_فرام_ساورسيلينيس": "pyramid_debugtoolbar.tbtools.Frame.sourcelines",
    "بيراميد_ديبوجتولبار_تبتولس_فرام_كونسول": "pyramid_debugtoolbar.tbtools.Frame.console",
    "بيراميد_ديبوجتولبار_تبتولس_فرام_يفال": "pyramid_debugtoolbar.tbtools.Frame.eval",
    "بيراميد_ديبوجتولبار_ترانسفورم_سيتينجس": "pyramid_debugtoolbar.transform_settings",
    "بيراميد_ديبوجتولبار_تولبار_اب_أضف_ديبوجتولبار_بانيل": "pyramid_debugtoolbar.toolbar_app.add_debugtoolbar_panel",
    "بيراميد_ديبوجتولبار_تولبار_اب_ريديريكت_عرض": "pyramid_debugtoolbar.toolbar_app.redirect_view",
    "بيراميد_ديبوجتولبار_تولبار_اب_ريكويست_عرض": "pyramid_debugtoolbar.toolbar_app.request_view",
    "بيراميد_ديبوجتولبار_تولبار_اب_س": "pyramid_debugtoolbar.toolbar_app.sse",
    "بيراميد_ديبوجتولبار_تولبار_اب_ماك_تولبار_اب": "pyramid_debugtoolbar.toolbar_app.make_toolbar_app",
    "بيراميد_ديبوجتولبار_تولبار_اب_ينجيكت_بارينت_اكتيون": "pyramid_debugtoolbar.toolbar_app.inject_parent_action",
    "بيراميد_ديبوجتولبار_تولبار_بروسيس_تراسيباك": "pyramid_debugtoolbar.toolbar.process_traceback",
    "بيراميد_ديبوجتولبار_تولبار_بيفوريريندير_سوبسكريبير": "pyramid_debugtoolbar.toolbar.beforerender_subscriber",
    "بيراميد_ديبوجتولبار_تولبار_تولبار_توين_فاكتوري": "pyramid_debugtoolbar.toolbar.toolbar_tween_factory",
    "بيراميد_ديبوجتولبار_تولبار_ديبوج_تولبار": "pyramid_debugtoolbar.toolbar.DebugToolbar",
    "بيراميد_ديبوجتولبار_تولبار_ديبوج_تولبار_بروسيس_ريسبونس": "pyramid_debugtoolbar.toolbar.DebugToolbar.process_response",
    "بيراميد_ديبوجتولبار_تولبار_ديبوج_تولبار_ينجيكت": "pyramid_debugtoolbar.toolbar.DebugToolbar.inject",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر": "pyramid_debugtoolbar.repr.debug_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور": "pyramid_debugtoolbar.repr.DebugReprGenerator",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_بيناري_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.binary_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_ديسباتش_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.dispatch_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_ديكوي_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.deque_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_ريجيكس_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.regex_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_ريندير_وبجيكت_فرّغ": "pyramid_debugtoolbar.repr.DebugReprGenerator.render_object_dump",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_صف_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.tuple_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_ضبط_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.set_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_فالباك_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.fallback_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_فروزينسيت_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.frozenset_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_فرّغ_لوكالس": "pyramid_debugtoolbar.repr.DebugReprGenerator.dump_locals",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_فرّغ_وبجيكت": "pyramid_debugtoolbar.repr.DebugReprGenerator.dump_object",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_قائمة_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.list_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_قاموس_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.dict_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_نص_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.text_repr",
    "بيراميد_ديبوجتولبار_ريبر_ديبوج_ريبر_جينيراتور_وبجيكت_ريبر": "pyramid_debugtoolbar.repr.DebugReprGenerator.object_repr",
    "بيراميد_ديبوجتولبار_ريبر_فرّغ": "pyramid_debugtoolbar.repr.dump",
    "بيراميد_ديبوجتولبار_ضبط_ريكويست_اوثوريزاتيون_رد_نداء": "pyramid_debugtoolbar.set_request_authorization_callback",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O": "pyramid_debugtoolbar.console.HTMLStringO",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_أغلق": "pyramid_debugtoolbar.console.HTMLStringO.close",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_ابحث": "pyramid_debugtoolbar.console.HTMLStringO.seek",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_اكتب": "pyramid_debugtoolbar.console.HTMLStringO.write",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_ريدلين": "pyramid_debugtoolbar.console.HTMLStringO.readline",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_ريسيت": "pyramid_debugtoolbar.console.HTMLStringO.reset",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_فلوش": "pyramid_debugtoolbar.console.HTMLStringO.flush",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_وريتيلينيس": "pyramid_debugtoolbar.console.HTMLStringO.writelines",
    "بيراميد_ديبوجتولبار_كونسول_HTML_نص_O_يساتي": "pyramid_debugtoolbar.console.HTMLStringO.isatty",
    "بيراميد_ديبوجتولبار_كونسول_ثريديد_تدفق": "pyramid_debugtoolbar.console.ThreadedStream",
    "بيراميد_ديبوجتولبار_كونسول_ثريديد_تدفق_بوش": "pyramid_debugtoolbar.console.ThreadedStream.push",
    "بيراميد_ديبوجتولبار_كونسول_ثريديد_تدفق_ديسبليهوك": "pyramid_debugtoolbar.console.ThreadedStream.displayhook",
    "بيراميد_ديبوجتولبار_كونسول_ثريديد_تدفق_فيتش": "pyramid_debugtoolbar.console.ThreadedStream.fetch",
    "بيراميد_ديبوجتولبار_كونسول_كونسول": "pyramid_debugtoolbar.console.Console",
    "بيراميد_ديبوجتولبار_كونسول_كونسول_يفال": "pyramid_debugtoolbar.console.Console.eval",
    "بيراميد_ديبوجتولبار_وتيلس_ادر_ين": "pyramid_debugtoolbar.utils.addr_in",
    "بيراميد_ديبوجتولبار_وتيلس_اس_ديسبلي_ديبوج_ور_خطأ": "pyramid_debugtoolbar.utils.as_display_debug_or_false",
    "بيراميد_ديبوجتولبار_وتيلس_اس_صحيح": "pyramid_debugtoolbar.utils.as_int",
    "بيراميد_ديبوجتولبار_وتيلس_اس_قائمة": "pyramid_debugtoolbar.utils.as_list",
    "بيراميد_ديبوجتولبار_وتيلس_اس_كر_سيباراتيد_قائمة": "pyramid_debugtoolbar.utils.as_cr_separated_list",
    "بيراميد_ديبوجتولبار_وتيلس_باتش_اترس": "pyramid_debugtoolbar.utils.patch_attrs",
    "بيراميد_ديبوجتولبار_وتيلس_تولبار_ستوراج": "pyramid_debugtoolbar.utils.ToolbarStorage",
    "بيراميد_ديبوجتولبار_وتيلس_تولبار_ستوراج_آخر": "pyramid_debugtoolbar.utils.ToolbarStorage.last",
    "بيراميد_ديبوجتولبار_وتيلس_تولبار_ستوراج_بوت": "pyramid_debugtoolbar.utils.ToolbarStorage.put",
    "بيراميد_ديبوجتولبار_وتيلس_تولبار_ستوراج_جلب": "pyramid_debugtoolbar.utils.ToolbarStorage.get",
    "بيراميد_ديبوجتولبار_وتيلس_جلب_سيتينج": "pyramid_debugtoolbar.utils.get_setting",
    "بيراميد_ديبوجتولبار_وتيلس_جلب_يكسك_اسم": "pyramid_debugtoolbar.utils.get_exc_name",
    "بيراميد_ديبوجتولبار_وتيلس_ديبوج_تولبار_ورل": "pyramid_debugtoolbar.utils.debug_toolbar_url",
    "بيراميد_ديبوجتولبار_وتيلس_ديكتريبر": "pyramid_debugtoolbar.utils.dictrepr",
    "بيراميد_ديبوجتولبار_وتيلس_ريبلاك_ينسينسيتيف": "pyramid_debugtoolbar.utils.replace_insensitive",
    "بيراميد_ديبوجتولبار_وتيلس_ريسولف_بانيل_كلاسيس": "pyramid_debugtoolbar.utils.resolve_panel_classes",
    "بيراميد_ديبوجتولبار_وتيلس_فورمات_سقل": "pyramid_debugtoolbar.utils.format_sql",
    "بيراميد_ديبوجتولبار_وتيلس_فورمات_فنام": "pyramid_debugtoolbar.utils.format_fname",
    "بيراميد_ديبوجتولبار_وتيلس_كومون_سيجمينت_عدد": "pyramid_debugtoolbar.utils.common_segment_count",
    "بيراميد_ديبوجتولبار_وتيلس_ماك_سوبريكويست": "pyramid_debugtoolbar.utils.make_subrequest",
    "بيراميد_ديبوجتولبار_وتيلس_وراب_حمّل": "pyramid_debugtoolbar.utils.wrap_load",
    "بيراميد_ديبوجتولبار_وتيلس_يسكاب": "pyramid_debugtoolbar.utils.escape",
    "بيراميد_ديبوجتولبار_ينكلوديم": "pyramid_debugtoolbar.includeme",
}

PYRAMID_DEBUGTOOLBAR_CONSTS = {
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_EXC_ROUTE_NAME": "pyramid_debugtoolbar.panels.traceback.EXC_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_ROOT_ROUTE_NAME": "pyramid_debugtoolbar.panels.traceback.ROOT_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_بانيلس_تراسيباك_ستاتيك_PATH": "pyramid_debugtoolbar.panels.traceback.STATIC_PATH",
    "بيراميد_ديبوجتولبار_بانيلس_توينس_ستاتيك_PATH": "pyramid_debugtoolbar.panels.tweens.STATIC_PATH",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_ROOT_ROUTE_NAME": "pyramid_debugtoolbar.panels.sqla.ROOT_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_بانيلس_سقلا_ستاتيك_PATH": "pyramid_debugtoolbar.panels.sqla.STATIC_PATH",
    "بيراميد_ديبوجتولبار_بانيلس_ينتروسبيكتيون_ستاتيك_PATH": "pyramid_debugtoolbar.panels.introspection.STATIC_PATH",
    "بيراميد_ديبوجتولبار_تبتولس_EXC_ROUTE_NAME": "pyramid_debugtoolbar.tbtools.EXC_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_تبتولس_FRAME_HTML": "pyramid_debugtoolbar.tbtools.FRAME_HTML",
    "بيراميد_ديبوجتولبار_تبتولس_ROOT_ROUTE_NAME": "pyramid_debugtoolbar.tbtools.ROOT_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_تبتولس_UTF8_كوكي": "pyramid_debugtoolbar.tbtools.UTF8_COOKIE",
    "بيراميد_ديبوجتولبار_تبتولس_ساورك_LINE_HTML": "pyramid_debugtoolbar.tbtools.SOURCE_LINE_HTML",
    "بيراميد_ديبوجتولبار_تبتولس_ساورك_TABLE_HTML": "pyramid_debugtoolbar.tbtools.SOURCE_TABLE_HTML",
    "بيراميد_ديبوجتولبار_تبتولس_ستاتيك_PATH": "pyramid_debugtoolbar.tbtools.STATIC_PATH",
    "بيراميد_ديبوجتولبار_تولبار_اب_ROOT_ROUTE_NAME": "pyramid_debugtoolbar.toolbar_app.ROOT_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_تولبار_اب_U_BLANK": "pyramid_debugtoolbar.toolbar_app.U_BLANK",
    "بيراميد_ديبوجتولبار_تولبار_اب_U_SSE_بيلود": "pyramid_debugtoolbar.toolbar_app.U_SSE_PAYLOAD",
    "بيراميد_ديبوجتولبار_تولبار_اب_ستاتيك_PATH": "pyramid_debugtoolbar.toolbar_app.STATIC_PATH",
    "بيراميد_ديبوجتولبار_تولبار_اب_سيتينجس_بريفيكس": "pyramid_debugtoolbar.toolbar_app.SETTINGS_PREFIX",
    "بيراميد_ديبوجتولبار_تولبار_ستاتيك_PATH": "pyramid_debugtoolbar.toolbar.STATIC_PATH",
    "بيراميد_ديبوجتولبار_ريبر_HELP_HTML": "pyramid_debugtoolbar.repr.HELP_HTML",
    "بيراميد_ديبوجتولبار_ريبر_وبجيكت_DUMP_HTML": "pyramid_debugtoolbar.repr.OBJECT_DUMP_HTML",
    "بيراميد_ديبوجتولبار_ستاتيك_PATH": "pyramid_debugtoolbar.STATIC_PATH",
    "بيراميد_ديبوجتولبار_سيتينجس_بريفيكس": "pyramid_debugtoolbar.SETTINGS_PREFIX",
    "بيراميد_ديبوجتولبار_وتيلس_EXC_ROUTE_NAME": "pyramid_debugtoolbar.utils.EXC_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_وتيلس_HAVE_بيجمينتس": "pyramid_debugtoolbar.utils.HAVE_PYGMENTS",
    "بيراميد_ديبوجتولبار_وتيلس_ROOT_ROUTE_NAME": "pyramid_debugtoolbar.utils.ROOT_ROUTE_NAME",
    "بيراميد_ديبوجتولبار_وتيلس_ستاتيك_PATH": "pyramid_debugtoolbar.utils.STATIC_PATH",
    "بيراميد_ديبوجتولبار_وتيلس_سيتينجس_بريفيكس": "pyramid_debugtoolbar.utils.SETTINGS_PREFIX",
}

IMPORT_MODULES = ['pyramid_debugtoolbar', 'pyramid_debugtoolbar.console', 'pyramid_debugtoolbar.panels', 'pyramid_debugtoolbar.panels.headers', 'pyramid_debugtoolbar.panels.introspection', 'pyramid_debugtoolbar.panels.logger', 'pyramid_debugtoolbar.panels.performance', 'pyramid_debugtoolbar.panels.renderings', 'pyramid_debugtoolbar.panels.request_vars', 'pyramid_debugtoolbar.panels.routes', 'pyramid_debugtoolbar.panels.session', 'pyramid_debugtoolbar.panels.settings', 'pyramid_debugtoolbar.panels.sqla', 'pyramid_debugtoolbar.panels.traceback', 'pyramid_debugtoolbar.panels.tweens', 'pyramid_debugtoolbar.panels.versions', 'pyramid_debugtoolbar.repr', 'pyramid_debugtoolbar.tbtools', 'pyramid_debugtoolbar.toolbar', 'pyramid_debugtoolbar.toolbar_app', 'pyramid_debugtoolbar.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyramid_debugtoolbar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAMID_DEBUGTOOLBAR_HELP = [
    "# pyramid_debugtoolbar - مكتبة pyramid_debugtoolbar للغة APL",
]

_PYRAMID_DEBUGTOOLBAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyramid_debugtoolbar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAMID_DEBUGTOOLBAR_CONSTS:
        return PYRAMID_DEBUGTOOLBAR_CONSTS[word]
    if word in PYRAMID_DEBUGTOOLBAR_FUNCS:
        return PYRAMID_DEBUGTOOLBAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAMID_DEBUGTOOLBAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAMID_DEBUGTOOLBAR_TOKEN.sub(_pyramid_debugtoolbar_replace, text)

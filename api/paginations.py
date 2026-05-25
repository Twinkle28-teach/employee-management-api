from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination
from rest_framework.response import Response


class CustomPagination(PageNumberPagination):
    page_query_param ='page'
    page_size = 10
    max_page_size = 100

    def get_paginated_response(self, data):
        return Response({
            'next':self.get_next_link(),
            'previous':self.get_previous_link(),
            'count':self.page.paginator.count,
            'page_size':self.page_size,
            'results': data

        })

class CustomLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 100
    limit_query_param = 'limit'      
    offset_query_param = 'offset'

    def get_paginated_response(self, data):
        return Response({
            'count': self.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'limit': self.limit,
            'offset': self.offset,
            'results':data
        })
    
    